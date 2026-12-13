class Solution {
public:
    string replaceDigits(string s) {
        int n = s.length();
        for(int i = 0; i < n; i++){
            if(i%2 != 0){
                char c = s[i-1]+(s[i]-'0');
                s[i] = c;
            }
        }

        return s;
    }
};