// Time Complexity : O(n^2), where n is the number of elements in nums
// Space Complexity : O(1) extra space (not counting the result list and the sort's internal stack)
// Did this code successfully run on Leetcode : Yes
// Any problem you faced while coding this : No problems faced


// Your code here along with comments explaining your approach
// I sort the array first, so I can use two pointers and also spot duplicates easily.
// I fix one number at index i, and then I look for the other two using left (just after i) and right (at the end).
// If the sum is less than 0, I need a bigger number, so I move left forward.
// If the sum is more than 0, I need a smaller number, so I move right backward.
// When the sum is 0, I add the triplet to my result list.
// Then I skip the repeated values on both sides and move both pointers, so I don't add the same triplet again.
// I also skip repeated values for i for the same reason.
// Once nums[i] is greater than 0, I stop, because three positive numbers can never add up to 0.
class Solution {
    public List<List<Integer>> threeSum(int[] nums) {
        int i=0;
        List<List<Integer>> result=new ArrayList<>();
        Arrays.sort(nums);
        while(i<nums.length-2){
            int left=i+1;
            int right=nums.length-1;
            while(left<right){
                
                if(nums[i]+nums[left]+nums[right]<0){
                    left++;
                }
                else if(nums[i]+nums[left]+nums[right]>0){
                    right--;
                }
                else{
                    List<Integer> list=new ArrayList<>(Arrays.asList(nums[i],nums[left],nums[right]));
                    result.add(list);
                    
                    while(left<right && nums[left+1]==nums[left]){
                        left++;
                    }
                    left++;
                    while(left < right && nums[right]==nums[right-1]){
                        right--;
                    }
                    right--;
                }
            }
            i++;
            while(nums[i]==nums[i-1] && i<nums.length-2){
                i++;
            }
            if(nums[i]>0){
                break;
            }
        }
        return result;
    }
}
