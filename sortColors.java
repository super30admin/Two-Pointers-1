// Approach: Partition 0s and 2s around 1s using three pointers in one pass.
// Time Complexity: O(n) — each element is visited or swapped at most a constant number of times.
// Space Complexity: O(1) — sorting is performed in place with constant pointers.
class Solution {

    public void swapp(int left, int right, int[] nums) {
        int temp = nums[left];
        nums[left] = nums[right];
        nums[right] = temp;
    }

    public void sortColors(int[] nums) {
        if (nums == null || nums.length <= 1) {
            return;
        }

        int zeroIdx = 0;
        int curr = 0;
        int twoIdx = nums.length - 1;

        while (curr <= twoIdx) {
            if (nums[curr] == 0) {
                swapp(zeroIdx, curr, nums);
                zeroIdx++;
                curr++;
            } else if (nums[curr] == 1) {
                curr++;
            } else { // nums[curr] == 2
                swapp(curr, twoIdx, nums);
                twoIdx--;
            }
        }
    }
}