#include <iostream>
#include "Record.h"
#include <algorithm>
#include <array>
#include <chrono>
#include <cstdint>
#include <numeric>
#include <random>
#include <string_view>
#include <vector>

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

    return records;
}
int main()
{

    

    return 0;
}
