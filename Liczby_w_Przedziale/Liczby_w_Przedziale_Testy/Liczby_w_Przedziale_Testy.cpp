// Liczby_w_Przedziale_Testy.cpp
// Testy jednostkowe, integracyjne i negatywne programu C++ (Liczby_w_Przedziale.cpp).
//
// Kod programu NIE jest zmieniany. Plik .cpp jest dolaczany bezposrednio, a jego main()
// zamieniamy na benchmark_main(), dzieki czemu testy moga wywolac caly program
// (z argumentami, tak jak z wiersza polecen) i sprawdzic kod wyjscia oraz wygenerowany CSV.
//
// Uruchomienie: Liczby_w_Przedziale_Testy.exe [prefiks]   (np. Unit, Integration, Negative)
#include <climits>
#include <initializer_list>
#include <iostream>
#include <map>
#include <sstream>

#define main benchmark_main
#include "../Liczby_w_Przedziale/Liczby_w_Przedziale.cpp"
#undef main

using Ids = std::vector<int64_t>;

// ---------- mini-framework ----------
struct Failure { std::string msg; };
struct TestCase { const char* name; void (*fn)(); };
static std::vector<TestCase>& Registry() { static std::vector<TestCase> r; return r; }

#define TEST(name) \
    static void name(); \
    static const bool reg_##name = (Registry().push_back({#name, &name}), true); \
    static void name()
#define CHECK(cond) do { if (!(cond)) throw Failure{std::string(__FILE__) + ":" + \
    std::to_string(__LINE__) + "  CHECK(" #cond ")"}; } while (0)
#define CHECK_THROWS(expr) do { bool threw_ = false; try { expr; } catch (const std::exception&) { threw_ = true; } \
    CHECK(threw_); } while (0)

// ---------- pomocnicze ----------
static std::vector<Record> Recs(std::initializer_list<Record> l) { return l; }
static Ids RunFilter(const std::vector<Record>& d, int64_t lo, int64_t hi) {
    Ids out; FilterRange(d, lo, hi, out); return out;
}

struct TempDir {
    fs::path path;
    TempDir() {
        static int n = 0;
        path = fs::temp_directory_path() /
               ("lwp_test_" + std::to_string(std::chrono::steady_clock::now().time_since_epoch().count()) +
                "_" + std::to_string(n++));
        fs::create_directories(path);
    }
    ~TempDir() { std::error_code ec; fs::remove_all(path, ec); }
};
static void WriteText(const fs::path& p, const std::string& text) {
    std::ofstream f(p, std::ios::binary); f << text;
}
static std::vector<std::string> ReadLines(const fs::path& p) {
    std::vector<std::string> v; std::ifstream f(p); std::string l;
    while (std::getline(f, l)) v.push_back(l);
    return v;
}
static std::vector<std::string> Split(const std::string& s, char d) {
    std::vector<std::string> v; std::string cur; std::istringstream in(s);
    while (std::getline(in, cur, d)) v.push_back(cur);
    return v;
}
static size_t CountOccurrences(const std::string& text, const std::string& what) {
    size_t n = 0, pos = 0;
    while ((pos = text.find(what, pos)) != std::string::npos) { ++n; pos += what.size(); }
    return n;
}

// Przechwytuje std::cerr (program loguje tam komunikaty)
struct CerrCapture {
    std::ostringstream buf; std::streambuf* old;
    CerrCapture() : old(std::cerr.rdbuf(buf.rdbuf())) {}
    ~CerrCapture() { std::cerr.rdbuf(old); }
    std::string str() const { return buf.str(); }
};
// Przywraca katalog roboczy po tescie
struct CwdGuard {
    fs::path old = fs::current_path();
    ~CwdGuard() { std::error_code ec; fs::current_path(old, ec); }
};
// Wywoluje caly program tak, jak z wiersza polecen
static int RunMain(const std::vector<std::string>& args, std::string* err = nullptr) {
    std::vector<std::string> store{"Liczby_w_Przedziale.exe"};
    store.insert(store.end(), args.begin(), args.end());
    std::vector<char*> argv;
    for (auto& s : store) argv.push_back(s.data());
    CerrCapture cap;
    int rc = benchmark_main(static_cast<int>(argv.size()), argv.data());
    if (err) *err = cap.str();
    return rc;
}

// =====================================================================
// TESTY JEDNOSTKOWE
// =====================================================================
TEST(Unit_Example_FromTask) {
    CHECK(RunFilter(Recs({{10, 2}, {20, 5}, {30, 8}}), 2, 5) == (Ids{10, 20}));
}
TEST(Unit_LowerBoundary_Included) {
    CHECK(RunFilter(Recs({{1, 1}}), 1, 100) == (Ids{1}));
}
TEST(Unit_UpperBoundary_Included) {
    CHECK(RunFilter(Recs({{1, 100}}), 1, 100) == (Ids{1}));
}
TEST(Unit_JustOutsideBoundaries_Excluded) {
    CHECK(RunFilter(Recs({{1, 0}, {2, 101}}), 1, 100).empty());
}
TEST(Unit_SingleElementInterval_ExactValueOnly) {
    CHECK(RunFilter(Recs({{1, 4}, {2, 5}, {3, 6}, {4, 5}}), 5, 5) == (Ids{2, 4}));
}
TEST(Unit_NegativeNumbers) {
    CHECK(RunFilter(Recs({{1, -101}, {2, -100}, {3, -50}, {4, -1}, {5, 0}}), -100, -1) == (Ids{2, 3, 4}));
}
TEST(Unit_IntervalSpanningZero) {
    CHECK(RunFilter(Recs({{1, -2}, {2, 0}, {3, 2}, {4, 3}}), -2, 2) == (Ids{1, 2, 3}));
}
TEST(Unit_EmptyInput_EmptyResult) {
    CHECK(RunFilter({}, 1, 100).empty());
}
TEST(Unit_NoHits_EmptyResult) {
    CHECK(RunFilter(Recs({{1, 500}, {2, -500}}), 1, 100).empty());
}
TEST(Unit_AllHits) {
    CHECK(RunFilter(Recs({{1, 10}, {2, 20}, {3, 30}}), 0, 100) == (Ids{1, 2, 3}));
}
TEST(Unit_HalfHits) {
    CHECK(RunFilter(Recs({{1, 10}, {2, 500}, {3, 20}, {4, -500}}), 0, 100) == (Ids{1, 3}));
}
TEST(Unit_InputOrderPreserved_UnsortedIds) {
    CHECK(RunFilter(Recs({{900, 5}, {3, 6}, {500, 7}, {42, 8}}), 5, 8) == (Ids{900, 3, 500, 42}));
}
TEST(Unit_ReturnsIds_NotValues) {
    Ids r = RunFilter(Recs({{777, 2}}), 2, 2);
    CHECK(r.size() == 1 && r[0] == 777);
}
TEST(Unit_DuplicateValues_AllReturned) {
    CHECK(RunFilter(Recs({{1, 5}, {2, 5}, {3, 5}}), 5, 5) == (Ids{1, 2, 3}));
}
TEST(Unit_ExtremeInt64Values) {
    auto d = Recs({{1, INT64_MIN}, {2, 0}, {3, INT64_MAX}});
    CHECK(RunFilter(d, INT64_MIN, INT64_MAX) == (Ids{1, 2, 3}));
    CHECK(RunFilter(d, INT64_MAX, INT64_MAX) == (Ids{3}));
    CHECK(RunFilter(d, INT64_MIN, INT64_MIN) == (Ids{1}));
}
TEST(Unit_FilterRange_ReturnsTrueForValidInterval) {
    Ids out; CHECK(FilterRange(Recs({{1, 1}}), 1, 1, out));
}
TEST(Unit_IntervalFor_KnownTypes) {
    int64_t lo = 0, hi = 0;
    CHECK(IntervalFor("None_Boundary", lo, hi) && lo == 1 && hi == 100);
    CHECK(IntervalFor("Half_Negative", lo, hi) && lo == -100 && hi == -1);
    CHECK(IntervalFor("All_Single", lo, hi) && lo == 5 && hi == 5);
    CHECK(IntervalFor("Low_Boundary", lo, hi) && lo == 1 && hi == 100);
}
TEST(Unit_LoadFile_TwoDatasets) {
    TempDir td;
    WriteText(td.path / "d.txt", "# Dataset: None_Boundary\n1,10\n2,-20\n# Dataset: All_Single\n3,5\n");
    auto s = LoadFile(td.path / "d.txt");
    CHECK(s.size() == 2);
    CHECK(s[0].name == "None_Boundary" && s[0].recs.size() == 2);
    CHECK(s[0].recs[1].id == 2 && s[0].recs[1].value == -20);
    CHECK(s[1].name == "All_Single" && s[1].recs.size() == 1);
}
TEST(Unit_LoadFile_CrlfBlankLinesAndSpaces) {
    TempDir td;
    WriteText(td.path / "d.txt", "# Dataset:   Half_Boundary\r\n\r\n 1 , 10 \r\n2,20\r\n");
    auto s = LoadFile(td.path / "d.txt");
    CHECK(s.size() == 1 && s[0].name == "Half_Boundary");
    CHECK(s[0].recs.size() == 2 && s[0].recs[0].id == 1 && s[0].recs[0].value == 10);
}
TEST(Unit_LoadFile_SkipsLineWithoutCommaAndRecordBeforeHeader) {
    TempDir td;
    WriteText(td.path / "d.txt", "5,10\n# Dataset: Half_Boundary\n1,50\n2\n3,60\n");
    auto s = LoadFile(td.path / "d.txt");
    CHECK(s.size() == 1 && s[0].recs.size() == 2);
    CHECK(s[0].recs[0].id == 1 && s[0].recs[1].id == 3);
}

// =====================================================================
// TESTY INTEGRACYJNE (plik -> wczytanie -> algorytm -> CSV, caly program)
// =====================================================================
TEST(Integration_FileToFilter_Pipeline) {
    TempDir td;
    WriteText(td.path / "d.txt",
              "# Dataset: Half_Boundary\r\n957,-8532\r\n1,1\r\n2,100\r\n3,50\r\n4,101\r\n");
    auto sets = LoadFile(td.path / "d.txt");
    CHECK(sets.size() == 1);
    int64_t lo, hi;
    CHECK(IntervalFor(sets[0].name, lo, hi));
    CHECK(RunFilter(sets[0].recs, lo, hi) == (Ids{1, 2, 3}));
}
TEST(Integration_LargeGeneratedFile_ExpectedHits) {
    TempDir td;
    std::string text = "# Dataset: Low_Boundary\n";
    for (int i = 0; i < 1000; ++i) text += std::to_string(1000 + i) + "," + std::to_string(i) + "\n";
    WriteText(td.path / "data_1000.txt", text);
    auto sets = LoadFile(td.path / "data_1000.txt");
    CHECK(sets.size() == 1 && sets[0].recs.size() == 1000);
    Ids r = RunFilter(sets[0].recs, 1, 100);        // wartosci 1..100 -> id 1001..1100
    CHECK(r.size() == 100 && r.front() == 1001 && r.back() == 1100);
}
TEST(Integration_Main_ProducesCorrectCsv) {
    TempDir td;
    WriteText(td.path / "data_a.txt",
              "# Dataset: None_Boundary\n1,500\n2,-3\n"
              "# Dataset: Half_Boundary\n10,1\n11,100\n12,101\n13,0\n"
              "# Dataset: All_Single\n20,5\n21,5\n");
    WriteText(td.path / "data_b.txt",
              "# Dataset: Low_Negative\n30,-100\n31,-1\n32,0\n33,-101\n");
    WriteText(td.path / "manifest.txt", "data_a.txt;123\ndata_b.txt;456\n");   // ma byc pominiety

    const int reps = 3;
    std::string csv = (td.path / "out.csv").string();
    CHECK(RunMain({td.path.string(), std::to_string(reps), csv}) == 0);

    auto lines = ReadLines(csv);
    CHECK(!lines.empty() && lines[0] == "lang,size,dataset,rep,time_ns,result_count,correct");
    CHECK(lines.size() == 1 + 4 * reps);

    std::map<std::string, std::pair<int, int>> expected = {   // dataset -> {rozmiar, trafienia}
        {"None_Boundary", {2, 0}}, {"Half_Boundary", {4, 2}},
        {"All_Single", {2, 2}},    {"Low_Negative", {4, 2}}};
    std::map<std::string, int> seen;
    for (size_t i = 1; i < lines.size(); ++i) {
        auto c = Split(lines[i], ',');
        CHECK(c.size() == 7 && c[0] == "cpp");
        CHECK(expected.count(c[2]) == 1);
        CHECK(std::stoi(c[1]) == expected[c[2]].first);
        CHECK(std::stoi(c[5]) == expected[c[2]].second);
        CHECK(std::stoll(c[4]) >= 0);
        ++seen[c[2]];
    }
    for (auto& kv : expected) CHECK(seen[kv.first] == reps);
}
TEST(Integration_Main_DefaultPaths_RelativeToWorkingDirectory) {
    // Bez argumentow program szuka <cwd>/../../Data i zapisuje <cwd>/../../Results/times_cpp.csv
    TempDir td;
    fs::path root = td.path;
    fs::path cwd = root / "a" / "b";
    fs::create_directories(cwd);
    fs::create_directories(root / "Data");
    fs::create_directories(root / "Results");
    WriteText(root / "Data" / "data_x.txt", "# Dataset: Half_Boundary\n1,5\n2,500\n3,100\n");

    CwdGuard guard;
    fs::current_path(cwd);
    std::string err;
    CHECK(RunMain({}, &err) == 0);

    auto lines = ReadLines(root / "Results" / "times_cpp.csv");
    CHECK(lines.size() == 1 + 200);                       // domyslnie 200 powtorzen
    auto c = Split(lines[1], ',');
    CHECK(c.size() == 7 && c[2] == "Half_Boundary" && c[5] == "2");
}
TEST(Integration_Main_EmptyFile_OnlyHeader) {
    TempDir td;
    WriteText(td.path / "data_empty.txt", "");
    std::string csv = (td.path / "out.csv").string();
    CHECK(RunMain({td.path.string(), "2", csv}) == 0);
    CHECK(ReadLines(csv).size() == 1);
}

// =====================================================================
// TESTY NEGATYWNE
// =====================================================================
TEST(Negative_InvalidInterval_LoGreaterThanHi_Rejected) {
    Ids out;
    CHECK(!FilterRange(Recs({{1, 5}}), 10, 1, out));
    CHECK(out.empty());
}
TEST(Negative_LoadFile_MissingFile_ReturnsEmpty) {
    CHECK(LoadFile("this_file_does_not_exist_12345.txt").empty());
}
TEST(Negative_LoadFile_MalformedNumbers_SkippedWithMessage) {
    TempDir td;
    WriteText(td.path / "d.txt",
              "# Dataset: Half_Boundary\n"
              "1,50\n"
              "abc,5\n"                       // id nie jest liczba
              "3,x\n"                         // value nie jest liczba
              ",7\n"                          // puste id
              "4,\n"                          // puste value
              "6,99999999999999999999\n"      // przepelnienie int64
              "7,-8\n");
    CerrCapture cap;
    auto s = LoadFile(td.path / "d.txt");
    CHECK(s.size() == 1 && s[0].recs.size() == 2);
    CHECK(s[0].recs[0].id == 1 && s[0].recs[1].id == 7);
    CHECK(CountOccurrences(cap.str(), "Pominieto bledna linie") == 5);
}
TEST(Negative_LoadFile_EmptyFile_NoDatasets) {
    TempDir td;
    WriteText(td.path / "d.txt", "");
    CHECK(LoadFile(td.path / "d.txt").empty());
}
TEST(Negative_LoadFile_HeaderWithoutDatasetKeyword_Ignored) {
    TempDir td;
    WriteText(td.path / "d.txt", "# komentarz\n1,2\n");
    CHECK(LoadFile(td.path / "d.txt").empty());
}
TEST(Negative_IntervalFor_UnknownName_False) {
    int64_t lo, hi;
    CHECK(!IntervalFor("None_Banana", lo, hi));
    CHECK(!IntervalFor("", lo, hi));
    CHECK(!IntervalFor("boundary", lo, hi));       // wielkosc liter ma znaczenie
}
TEST(Negative_Main_MissingDataDirectory_ReturnsError) {
    std::string err;
    CHECK(RunMain({"no_such_dir_98765", "1", "x.csv"}, &err) == 1);
    CHECK(err.find("Nie znaleziono katalogu z danymi") != std::string::npos);
}
TEST(Negative_Main_EmptyDirectory_ReturnsError) {
    TempDir td;
    CHECK(RunMain({td.path.string(), "1", (td.path / "o.csv").string()}) == 1);
}
TEST(Negative_Main_OnlyManifest_ReturnsError) {
    TempDir td;
    WriteText(td.path / "manifest.txt", "data_1000.txt;1\n");
    CHECK(RunMain({td.path.string(), "1", (td.path / "o.csv").string()}) == 1);
}
TEST(Negative_Main_ResultsFolderMissing_ReturnsError) {
    TempDir td;
    WriteText(td.path / "d.txt", "# Dataset: None_Boundary\n1,2\n");
    std::string bad = (td.path / "no_such_subdir" / "o.csv").string();
    std::string err;
    CHECK(RunMain({td.path.string(), "1", bad}, &err) == 1);
    CHECK(err.find("Nie moge utworzyc pliku CSV") != std::string::npos);
}
TEST(Negative_Main_CsvParentIsFile_ReturnsError) {
    TempDir td;
    WriteText(td.path / "d.txt", "# Dataset: None_Boundary\n1,2\n");
    std::string bad = (td.path / "d.txt" / "o.csv").string();   // "folder" nadrzedny jest plikiem
    CHECK(RunMain({td.path.string(), "1", bad}) == 1);
}
TEST(Negative_Main_NonNumericReps_Throws) {
    TempDir td;
    WriteText(td.path / "d.txt", "# Dataset: None_Boundary\n1,2\n");
    CHECK_THROWS(RunMain({td.path.string(), "abc", (td.path / "o.csv").string()}));
}
TEST(Negative_Main_ZeroReps_OnlyHeader) {
    TempDir td;
    WriteText(td.path / "d.txt", "# Dataset: None_Boundary\n1,2\n");
    std::string csv = (td.path / "o.csv").string();
    CHECK(RunMain({td.path.string(), "0", csv}) == 0);
    CHECK(ReadLines(csv).size() == 1);
}
TEST(Negative_Main_UnknownIntervalSkipped_NoRows) {
    TempDir td;
    WriteText(td.path / "d.txt", "# Dataset: None_Banana\n1,2\n");
    std::string csv = (td.path / "o.csv").string();
    std::string err;
    CHECK(RunMain({td.path.string(), "3", csv}, &err) == 0);
    CHECK(ReadLines(csv).size() == 1);                       // tylko naglowek
    CHECK(err.find("pomijam None_Banana") != std::string::npos);
}

// ---------- runner ----------
int main(int argc, char** argv) {
    std::string filter = argc > 1 ? argv[1] : "";
    int passed = 0, failed = 0;
    for (auto& t : Registry()) {
        if (!filter.empty() && std::string(t.name).rfind(filter, 0) != 0) continue;
        try {
            t.fn();
            std::cout << "[ PASS ] " << t.name << "\n"; ++passed;
        } catch (const Failure& f) {
            std::cout << "[ FAIL ] " << t.name << "\n         " << f.msg << "\n"; ++failed;
        } catch (const std::exception& e) {
            std::cout << "[ FAIL ] " << t.name << "\n         wyjatek: " << e.what() << "\n"; ++failed;
        }
    }
    std::cout << "\nWynik: " << passed << " zaliczonych, " << failed << " niezaliczonych\n";
    return failed ? 1 : 0;
}
