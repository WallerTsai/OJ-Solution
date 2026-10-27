#include <vector>
#include <string>
#include <algorithm>

using namespace std;

class Solution {
public:
    vector<string> createGrid(int m, int n) {
        vector<string> ans(m);
        ans[0].resize(n, '.');
        for (int i = 1; i < m; i++) {
            ans[i].resize(n, '#');
            ans[i][n - 1] = '.';
        }
        
        return ans;

    }
};

class Solution {
public:
    vector<string> createGrid(int m, int n) {
        vector<string> ans(m, string(n-1, '#')+".");
        ans[0] = string(n, '.');
        return ans;
    }
};

