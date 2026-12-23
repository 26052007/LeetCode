class Solution {
public:
    long long appealSum(string s) {
        long long ans = 0;
        int n = s.size();
        int last[26];
        for (int i = 0; i < 26; ++i) {
            last[i] = -1;
        }

        for (int i = 0; i < n; ++i) {
            int c = s[i] - 'a';
            ans += (long long)(i - last[c]) * (n - i);
            last[c] = i;
        }

        return ans;
    }
};
