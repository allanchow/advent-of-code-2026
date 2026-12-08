#include <iostream>
#include <fstream>
#include <string>
#include <vector>
#include <unordered_map>
#include <algorithm>

int main() {
    std::cout << "Advent of Code 2026" << '\n';
    std::cout << "Day 1 - C++17" << '\n';
    std::cout << "Hello, C++!" << '\n';
    std::cout << "I am learning programming!" << '\n';

    std::ifstream file("input");
    std::vector<int> numbers;
    std::unordered_map<int, int> frequency;
    

    if (!file) {
        std::cout << "Cannot open input file!" << '\n';
        return 1;
    }

    std::string line;
    while (std::getline(file, line)) {
        int number = std::stoi(line);
        numbers.push_back(number);

        frequency[number] = frequency[number] + 1;
    }


    std::vector<std::pair<int, int>> ranked;

    for (const auto& item : frequency) {
    ranked.push_back(item);
}

    std::sort(ranked.begin(), ranked.end(), [](const std::pair<int, int>& a, const std::pair<int, int>& b) {
        return a.second < b.second;
    });

    for (const auto& item : ranked) {
        std::cout << item.first << " appears "
                  << item.second << " times" << '\n';
    }

    std::cout << "Total IDs: " << numbers.size() << '\n';

    int first = ranked.at(0).first;
    int second = ranked.at(1).first;
    int third = ranked.at(2).first;

    int result = first * second * third;
    std::cout << "Answer: " << result << '\n';

    return 0;
}