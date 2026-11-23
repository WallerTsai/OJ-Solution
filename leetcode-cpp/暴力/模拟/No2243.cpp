#include <algorithm>
#include <charconv>
#include <string>
using namespace std;

class Solution {
public:
    string digitSum(string s, int k) {
        while (s.size() > static_cast<size_t>(k)) {
            const int n = s.size();
            char* data = s.data();
            char* out = data;
            for (int i = 0; i < n; i += k) {
                int total = 0;
                const int end = min(i + k, n);
                for (int j = i; j < end; ++j) {
                    total += data[j] - '0';
                }
                // 数字和的位数不超过本组长度，不会覆盖尚未读取的字符。
                out = to_chars(out, data + n, total).ptr;
            }
            s.resize(out - data);
        }
        return s;
    }
};
