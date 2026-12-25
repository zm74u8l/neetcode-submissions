class Solution {
    public int longestConsecutive(int[] nums) {
        int max = 1;

        if (nums.length == 0){
            return 0;
        }

        Arrays.sort(nums);
        int prev = nums[0];


        int currMax = 1;
        for (int i = 1; i < nums.length; i++){
            int thisNum = nums[i];
            if (thisNum == prev + 1) {
                prev = thisNum;
                currMax +=1;
                max = Math.max(currMax, max);
            }else if (thisNum == prev) {
                continue;
            }else{
                max = Math.max(currMax, max);
                prev = thisNum;
                currMax = 1;
            }
        }
        return max;
    }
}
