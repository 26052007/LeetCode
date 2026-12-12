class Solution {
public:
    long long maxProduct(vector<int>& nums) {
        long long n = nums.size();
        vector<int> v;
        for(int i = 0 ; i < n; i++){
            long long c = abs(nums[i]);
            v.push_back(c);
        }

        sort(v.begin(), v.end());
        long long a = v[n-1];
        long long b = v[n-2];
        long long ans = 100000*a*b;
        return ans;

    }
};