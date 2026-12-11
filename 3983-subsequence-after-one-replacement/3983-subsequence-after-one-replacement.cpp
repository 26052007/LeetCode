class Solution {
public:
    bool canMakeSubsequence(string s, string t) {
        int n = s.length();
        int m = t.length();
        
        if (n > m) return false;
        
        vector<int> pref(n, -1);
        int i = 0, j = 0;
        while (i < n && j < m) {
            if (s[i] == t[j]) {
                pref[i] = j;
                i++;    
            }
            j++;
        }
        
        if (i == n) return true;
        
        vector<int> suff(n, -1);
        i = n - 1;
        j = m - 1;
        while (i >= 0 && j >= 0) {
            if (s[i] == t[j]) {
                suff[i] = j;
                i--;
            }
            j--;
        }
        
        for (int idx = 0; idx < n; idx++) {
            int left_end = (idx == 0) ? -1 : pref[idx - 1];
            int right_start = (idx == n - 1) ? m : suff[idx + 1];
            
            if (idx > 0 && left_end == -1) continue;
            if (idx < n - 1 && right_start == -1) continue;
            
            if (left_end + 1 < right_start) {
                return true;
            }
        }
        
        return false;
    }
};