
#include <iostream>
#include <fstream>
#include <vector>
#include <string>
#include <set>
#include <utility>

using namespace std;

// Count all squares in the grid
long long count_squares(const vector<string>& grid) {

    // Step 1: Collect all tree coordinates
    set<pair<int, int>> tree_set;

    for (size_t row = 0; row < grid.size(); row++) {
        for (size_t col = 0; col < grid[row].size(); col++) {

            if (grid[row][col] == '#') {
                tree_set.insert({
                    static_cast<int>(row),
                    static_cast<int>(col)
                });
            }
        }
    }

    // Step 2: Convert set to vector for pair iteration
    vector<pair<int, int>> trees(
        tree_set.begin(), tree_set.end()
    );

    long long total_squares = 0;

    // Step 3: Generate every unique pair of trees
    for (size_t i = 0; i < trees.size(); i++) {
        for (size_t j = i + 1; j < trees.size(); j++) {

            auto a = trees[i];
            auto b = trees[j];

            // Step 4: Calculate vector A -> B
            int dr = b.first - a.first;
            int dc = b.second - a.second;

            // Step 5: Rotate the vector in both directions
            pair<int, int> rotations[2] = {
                {-dc, dr},
                {dc, -dr}
            };

            for (const auto& rotation : rotations) {

                int new_dr = rotation.first;
                int new_dc = rotation.second;

                // Step 6: Calculate the other two corners
                pair<int, int> c = {
                    b.first + new_dr,
                    b.second + new_dc
                };

                pair<int, int> d = {
                    a.first + new_dr,
                    a.second + new_dc
                };

                // Step 7: Check whether both corners contain trees
                if (tree_set.count(c) > 0 &&
                    tree_set.count(d) > 0) {

                    total_squares++;
                }
            }
        }
    }

    // Step 8: Remove duplicate counting
    return total_squares / 4;
}

int main() {

    // Step 1: Open input file
    ifstream input_file("input.txt");

    if (!input_file) {
        cerr << "Error: Cannot open input.txt" << endl;
        return 1;
    }

    // Step 2: Read grid
    vector<string> grid;
    string line;

    while (getline(input_file, line)) {
        if (!line.empty()) {
            grid.push_back(line);
        }
    }

    input_file.close();

    // Step 3: Check whether grid is empty
    if (grid.empty()) {
        cerr << "Error: Grid is empty" << endl;
        return 1;
    }

    // Step 4: Calculate answer
    long long answer = count_squares(grid);

    // Step 5: Print result
    cout << "Part 2 answer: " << answer << endl;

    return 0;
}
