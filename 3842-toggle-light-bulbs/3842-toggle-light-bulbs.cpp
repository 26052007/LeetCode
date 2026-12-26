class Solution {
public:
    vector<int> toggleLightBulbs(vector<int>& bulbs) {
        int n = bulbs.size();

        vector<int> v(101,0);
        for(int i = 0 ; i < n; i++){
            if(v[bulbs[i]] == 0){
                v[bulbs[i]] = 1;
            } 
            else{
                v[bulbs[i]] = 0;
            }
        }

        vector<int> ans;
        for(int i = 0; i < 101; i++){
            if(v[i] != 0){
                ans.push_back(i);
            }
        }


        return ans;
    }
};