#include <algorithm>
#include <chrono>
#include <cstdint>
#include <filesystem>
#include <fstream>
#include <iostream>
#include <string>
#include <system_error>
#include <vector>
namespace fs = std::filesystem;

struct Record { int64_t id; int64_t value; };
struct Dataset { std::string name; std::vector<Record> recs; };

bool FilterRange(const std::vector<Record>& data, int64_t lo, int64_t hi,
    std::vector<int64_t>& out) {
    if (lo > hi) return false;         
    for (size_t i = 0; i < data.size(); ++i)
        if (data[i].value >= lo && data[i].value <= hi)
            out.push_back(data[i].id);
    return true;
}

std::vector<Dataset> LoadFile(const fs::path& p) {
    std::vector<Dataset> sets;
    std::ifstream f(p);
    std::string line;
    while (std::getline(f, line)) {
        if (!line.empty() && line.back() == '\r') line.pop_back();
        if (line.empty()) continue;
        if (line[0] == '#') {
            auto pos = line.find("Dataset:");
            if (pos != std::string::npos) {
                std::string n = line.substr(pos + 8);
                n.erase(0, n.find_first_not_of(" \t"));
                sets.push_back({ n,{} });
            }
            continue;
        }
        auto c = line.find(',');
        if (c == std::string::npos || sets.empty()) continue;
        try {
            sets.back().recs.push_back({ std::stoll(line.substr(0, c)),
                                         std::stoll(line.substr(c + 1)) });
        }
        catch (const std::exception&) {
            std::cerr << "Pominieto bledna linie: " << line << "\n";
        }
    }
    return sets;
}

bool IntervalFor(const std::string& name, int64_t& lo, int64_t& hi) {
    auto u = name.rfind('_');
    std::string t = (u == std::string::npos) ? name : name.substr(u + 1);
    if (t == "Boundary") { lo = 1;    hi = 100; return true; }
    if (t == "Negative") { lo = -100; hi = -1;  return true; }
    if (t == "Single") { lo = 5;    hi = 5;   return true; }
    return false;
}

int main(int argc, char** argv) {
    fs::path rootDir = fs::current_path() / ".." / "..";
    fs::path dir = argc > 1 ? argv[1] : rootDir / "Data";
    int reps = argc > 2 ? std::stoi(argv[2]) : 200;
    fs::path csvPath = argc > 3 ? argv[3] : rootDir / "Results" / "times_cpp.csv";
    std::cerr << "Katalog roboczy: " << fs::current_path() << "\n";
    std::cerr << "Katalog roboczy: " << fs::current_path() << "\n";
    std::cerr << "Szukam danych w: " << fs::absolute(dir) << "\n";

    std::error_code ec;
    if (!fs::is_directory(dir, ec)) {
        std::cerr << "Nie znaleziono katalogu z danymi.\n"
            << "Podaj sciezke jako pierwszy argument, np. Liczby_w_Przedziale.exe C:\\sciezka\\do\\data\n";
        return 1;
    }

    std::vector<fs::path> files;
    for (auto& e : fs::directory_iterator(dir))
        if (e.path().extension() == ".txt" && e.path().filename() != "manifest.txt")
            files.push_back(e.path());
    std::sort(files.begin(), files.end());

    if (files.empty()) {
        std::cerr << "Brak plikow .txt w: " << fs::absolute(dir) << "\n";
        return 1;
    }

    std::ofstream csv(csvPath);
    if (!csv) { std::cerr << "Nie moge utworzyc pliku CSV: " << csvPath << "\n"; return 1; }
    csv << "lang,size,dataset,rep,time_ns,result_count,correct\n";

    volatile size_t sink = 0;
    int rejected = 0;
    for (auto& p : files) {
        std::cerr << "Przetwarzam: " << p.filename().string() << "\n";
        for (auto& ds : LoadFile(p)) {
            int64_t lo, hi;
            if (!IntervalFor(ds.name, lo, hi)) { std::cerr << "pomijam " << ds.name << "\n"; continue; }
            for (int r = 0; r < reps; ++r) {
                std::vector<int64_t> out;                
                auto t0 = std::chrono::steady_clock::now();
                FilterRange(ds.recs, lo, hi, out);
                auto t1 = std::chrono::steady_clock::now();
                sink = sink + out.size();

                size_t k = 0; bool ok = true;
                for (auto& rec : ds.recs)
                    if (rec.value >= lo && rec.value <= hi) {
                        if (k >= out.size() || out[k] != rec.id) { ok = false; break; }
                        ++k;
                    }
                if (!ok || k != out.size()) { ++rejected; continue; }

                csv << "cpp," << ds.recs.size() << "," << ds.name << "," << r << ","
                    << std::chrono::duration_cast<std::chrono::nanoseconds>(t1 - t0).count()
                    << "," << out.size() << ",true\n";
            }
        }
    }
    std::cerr << "Gotowe. Odrzucone proby: " << rejected << "\nWynik: " << csvPath << "\n";
    return 0;
}