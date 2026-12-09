public class Solution {
    public int[] TwoSum(int[] nums, int target) {
        Dictionary<int,int> seen = new Dictionary<int, int>();

        for(int i =0;  i<= nums.Length; i++){
            int digit = target - nums[i];
            if(seen.ContainsKey(digit)){
                return [seen[digit], i];
            }

            seen[nums[i]] = i;
        }
        return [];
    }
}