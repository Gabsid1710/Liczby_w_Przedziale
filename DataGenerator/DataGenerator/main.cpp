#include <iostream>
#include "Record.h"
#include <algorithm>
#include <array>
#include <cstdint>
#include <random>
#include <string_view>
#include <vector>
#include <fstream>
#include <stdexcept>
#include <string>


constexpr std::array<std::size_t, 3> sizes = { 1000, 10000, 100000 };
constexpr std::uint32_t seed = 20261127;
std::mt19937 generator(seed);

struct MatchRatio
{
    std::string_view name;
    unsigned int percentage;
};

constexpr std::array<MatchRatio, 4> match_ratios =
{{
    {"None", 0},
    {"Low", 1},
    {"Half", 50},
    {"All", 100}
}};

enum class IntervalType
{
    Boundary,
    Negative,
    Single
};

constexpr std::array<IntervalType, 3> interval_types =
{
    IntervalType::Boundary,
    IntervalType::Negative,
    IntervalType::Single
};

struct SearchInterval
{
    int min;
    int max;
};

SearchInterval get_interval(IntervalType interval_type)
{
    switch (interval_type)
    {
    case IntervalType::Boundary:
        return { 1, 100 };

    case IntervalType::Negative:
        return { -100, -1 };

    case IntervalType::Single:
        return { 5, 5 };
    }
    throw std::invalid_argument("Unknown interval type");
}

std::vector<Record> make_data(
    std::size_t size,
    const MatchRatio& ratio,
    IntervalType interval_type,
    std::mt19937& generator)
{
    std::vector<Record> records;
    records.reserve(size);
    std::size_t matching_count = size * ratio.percentage / 100;

    SearchInterval interval = get_interval(interval_type);

    std::uniform_int_distribution<int> matching_distribution(interval.min, interval.max);
    std::uniform_int_distribution<int> non_matching_distribution(-10000, 10000);

    for (std::size_t i = 0; i < matching_count; i++)
    {
        int value;
        if (i == 0) value = interval.min;
        else if (i == 1) value = interval.max;
        else value = matching_distribution(generator);

        records.push_back({ static_cast<int>(i + 1), value });
    }

    for (std::size_t i = matching_count; i < size; i++)
    {
        int value;
        do
        {
            value = non_matching_distribution(generator);
        } while (value >= interval.min && value <= interval.max);

        records.push_back({ static_cast<int>(i + 1), value });
    }

    std::shuffle(records.begin(), records.end(), generator);
    return records;
}

std::uint64_t fingerprint(const std::vector<Record>& records)
{
    std::uint64_t result = 1469598103934665603ULL;

    for (const Record& record : records)
    {
        result ^= static_cast<std::uint32_t>(record.id);
        result *= 1099511628211ULL;

        result ^= static_cast<std::uint32_t>(record.value);
        result *= 1099511628211ULL;
    }

    return result;
}

int main()
{
    for (std::size_t size : sizes)
    {
        std::ofstream file("../../Data/data_" + std::to_string(size) + ".txt");

        if (!file.is_open())
        {
            std::cerr << "Nie można utworzyć pliku dla rozmiaru " << size << '\n';
            return 1;
        }
        std::vector<Record> all_records;

        for (const MatchRatio& ratio : match_ratios)
        {
            for (IntervalType interval_type : interval_types)
            {
                std::vector<Record> records = make_data(
                    size,
                    ratio,
                    interval_type,
                    generator);

                all_records.insert(all_records.end(), records.begin(), records.end());

                file << "# Dataset: " << ratio.name << "_";

                switch (interval_type)
                {
                case IntervalType::Boundary:
                    file << "Boundary";
                    break;

                case IntervalType::Negative:
                    file << "Negative";
                    break;

                case IntervalType::Single:
                    file << "Single";
                    break;
                }

                file << '\n';

                for (const Record& record : records)
                {
                    file << record.id << ',' << record.value << '\n';
                }

                file << '\n';



            }
        }
                file.close();

                std::ofstream manifest("../../Data/manifest.txt", std::ios::app);

                if (!manifest.is_open())
                {
                    std::cerr << "Could not open manifest file.\n";
                    return 1;
                }

                manifest << "data_" << size << ".txt;" << fingerprint(all_records) << '\n';
    }

    return 0;
}
