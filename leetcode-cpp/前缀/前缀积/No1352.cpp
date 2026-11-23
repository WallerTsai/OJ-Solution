#include <bits/stdc++.h>
using namespace std;

class ProductOfNumbers {
    vector<int> pre_prod = {1};

public:
    ProductOfNumbers() {
    }
    
    void add(int num) {
        if (num != 0) {
            pre_prod.push_back(pre_prod.back() * num);
        } else {
            pre_prod = {1};
        }
    }
    
    int getProduct(int k) {
        int n = pre_prod.size();
        if (n <= k) {
            return 0;
        }
        return pre_prod[n - 1] / pre_prod[n - 1 - k];
    }
};
