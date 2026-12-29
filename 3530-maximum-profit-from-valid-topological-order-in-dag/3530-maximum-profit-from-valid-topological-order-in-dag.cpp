class Solution {
public:
    int maxProfit(int n, vector<vector<int>>& edges, vector<int>& score) {
        if (edges.empty()) {
            vector<int> s = score;
            sort(s.begin(), s.end());
            int ans = 0;
            for (int i = 0; i < n; ++i) {
                ans += (i + 1) * s[i];
            }
            return ans;
        }

        vector<int> pre(n, 0);
        for (const auto& e : edges) {
            pre[e[1]] |= (1 << e[0]);
        }

        int full = 1 << n;
        vector<int> dp(full, -1);
        dp[0] = 0;

        for (int mask = 0; mask < full; ++mask) {
            if (dp[mask] == -1) continue;
            int pos = __builtin_popcount(mask) + 1;
            int rem = (full - 1) ^ mask;
            while (rem) {
                int bit = rem & -rem;
                int i = __builtin_ctz(bit);
                rem ^= bit;
                if ((mask & pre[i]) == pre[i]) {
                    int nextMask = mask | bit;
                    int val = dp[mask] + pos * score[i];
                    if (val > dp[nextMask]) {
                        dp[nextMask] = val;
                    }
                }
            }
        }

        return dp[full - 1];
    }
};
