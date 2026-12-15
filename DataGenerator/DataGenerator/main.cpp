
#include <iostream>
#include "Record.h"
#include <algorithm>
#include <cstdint>
#include <random>
#include <vector>
#include <fstream>
#include <stdexcept>
#include <string>
#include <limits>
#include <nlohmann/json.hpp>

using json = nlohmann::json;

struct MatchRatio
{
    std::string name;
    unsigned int percentage;
};

struct SearchInterval
{
    std::string name;
    int min;
    int max;
};

struct ValueRange
{
    int min;
    int max;
};

struct ExperimentConfig
{
    std::uint32_t seed;
    std::vector<std::size_t> sizes;
    std::vector<MatchRatio> match_ratios;
    std::vector<SearchInterval> intervals;
    ValueRange value_range;
};

ExperimentConfig load_config(const std::string& path)
{
    std::ifstream config_file(path);

    if (!config_file.is_open())
    {
        throw std::runtime_error("Cannot open experiment_config.json");
    }

    json config;
    config_file >> config;

    if (config.at("schema_version").get<int>() != 1)
    {
        throw std::runtime_error("Unsupported configuration schema version");
    }

    ExperimentConfig result;

    std::uint64_t seed = config.at("seed").get<std::uint64_t>();

    if (seed > std::numeric_limits<std::uint32_t>::max())
    {
        throw std::runtime_error("Seed is out of range");
    }

    result.seed = static_cast<std::uint32_t>(seed);

    for (const auto& size : config.at("sizes"))
    {
        std::size_t value = size.get<std::size_t>();

        if (value == 0)
        {
            throw std::runtime_error("Dataset size must be greater than zero");
        }

        result.sizes.push_back(value);
    }

    if (result.sizes.empty())
    {
        throw std::runtime_error("No dataset sizes specified");
    }

    for (const auto& ratio : config.at("match_ratios"))
    {
        MatchRatio value
        {
            ratio.at("name").get<std::string>(),
            ratio.at("percentage").get<unsigned int>()
        };

        if (value.name.empty() || value.percentage > 100)
        {
            throw std::runtime_error("Invalid match ratio");
        }

        result.match_ratios.push_back(value);
    }

    if (result.match_ratios.empty())
    {
        throw std::runtime_error("No match ratios specified");
    }

    for (const auto& interval : config.at("intervals"))
    {
        SearchInterval value
        {
            interval.at("name").get<std::string>(),
            interval.at("min").get<int>(),
            interval.at("max").get<int>()
        };

        if (value.name.empty() || value.min > value.max)
        {
            throw std::runtime_error("Invalid search interval");
        }

        result.intervals.push_back(value);
    }

    if (result.intervals.empty())
    {
        throw std::runtime_error("No intervals specified");
    }

    result.value_range.min =
        config.at("value_range").at("min").get<int>();

    result.value_range.max =
        config.at("value_range").at("max").get<int>();

    if (result.value_range.min > result.value_range.max)
    {
        throw std::runtime_error("Invalid value range");
    }

    for (const auto& interval : result.intervals)
    {
        if (interval.min >= result.value_range.min &&
            interval.max <= result.value_range.max)
        {
            if (interval.min == result.value_range.min &&
                interval.max == result.value_range.max)
            {
                throw std::runtime_error(
                    "Value range cannot be identical to a search interval");
            }
        }
    }

    return result;
}

std::vector<Record> make_data(
    std::size_t size,
    const MatchRatio& ratio,
    const SearchInterval& interval,
    const ValueRange& value_range,
    std::mt19937& generator)
{
    std::vector<Record> records;
    records.reserve(size);

    std::size_t matching_count =
        size * ratio.percentage / 100;

    std::uniform_int_distribution<int> matching_distribution(
        interval.min, interval.max);

    std::uniform_int_distribution<int> non_matching_distribution(
        value_range.min, value_range.max);

    for (std::size_t i = 0; i < matching_count; i++)
    {
        int value;

        if (i == 0)
            value = interval.min;
        else if (i == 1)
            value = interval.max;
        else
            value = matching_distribution(generator);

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
    try
    {
        ExperimentConfig config = load_config("experiment_config.json");

        std::mt19937 generator(config.seed);

        for (std::size_t size : config.sizes)
        {
            std::ofstream file(
                "Data/data_" + std::to_string(size) + ".txt");

            if (!file.is_open())
            {
                throw std::runtime_error(
                    "Cannot create dataset file for size " +
                    std::to_string(size));
            }

            std::vector<Record> all_records;

            for (const MatchRatio& ratio : config.match_ratios)
            {
                for (const SearchInterval& interval : config.intervals)
                {
                    std::vector<Record> records = make_data(
                        size,
                        ratio,
                        interval,
                        config.value_range,
                        generator);

                    all_records.insert(
                        all_records.end(),
                        records.begin(),
                        records.end());

                    file << "# Dataset: "
                        << ratio.name << "_"
                        << interval.name << '\n';

                    for (const Record& record : records)
                    {
                        file << record.id << ','
                            << record.value << '\n';
                    }

                    file << '\n';
                }
            }

            file.close();

            std::ofstream manifest(
                "Data/manifest.txt",
                std::ios::app);

            if (!manifest.is_open())
            {
                throw std::runtime_error(
                    "Could not open manifest file");
            }

            manifest << "data_" << size << ".txt;"
                << fingerprint(all_records) << '\n';
        }
    }
    catch (const std::exception& error)
    {
        std::cerr << "Error: " << error.what() << '\n';
        return 1;
    }

    return 0;
}
