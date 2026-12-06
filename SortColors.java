// Time Complexity : O(N)
// Space Complexity : O(1)
// Did this code successfully run on Leetcode : yes
// Any problem you faced while coding this : no
class Solution {
    public void sortColors(int[] nums) {
        int left = 0;
        int curr = 0;
        int right = nums.length - 1;

        int temp = 0;
        while(curr <= right){
            if(nums[curr] == 0){
                temp = nums[left];
                nums[left] = nums[curr];
                nums[curr] = temp;
                left++;
                curr++;
            }else if(nums[curr] == 2){
                temp = nums[curr];
                nums[curr] = nums[right];
                nums[right] = temp;
                right--;
            }else{
                curr++;
            }
        }
    }
}