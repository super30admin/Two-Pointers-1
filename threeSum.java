// Approach: Sort the array, then use two pointers for each fixed element to find unique triplets.
// Time Complexity: O(n^2) — sorting is O(n log n), and the nested two-pointer scans take O(n^2).
// Space Complexity: O(log n) — sorting uses stack space; result storage is excluded.
class Solution {
    public List<List<Integer>> threeSum(int[] nums) {
        List<List<Integer>> result = new ArrayList<>();
        if (nums == null || nums.length < 3) {
            return result;
        }

        Arrays.sort(nums);

        for (int i = 0; i < nums.length - 2; i++) {
            // Skip duplicate values for the first element
            if (i > 0 && nums[i] == nums[i - 1]) {
                continue;
            }

            // Since nums is sorted, no valid triplet can start with a positive number
            if (nums[i] > 0) {
                break;
            }

            int left = i + 1;
            int right = nums.length - 1;
            int target = -nums[i];

            while (left < right) {
                int twoSum = nums[left] + nums[right];

                if (twoSum == target) {
                    result.add(Arrays.asList(nums[i], nums[left], nums[right]));

                    // Skip duplicate values for left and right
                    while (left < right && nums[left] == nums[left + 1]) {
                        left++;
                    }
                    while (left < right && nums[right] == nums[right - 1]) {
                        right--;
                    }

                    left++;
                    right--;
                } else if (twoSum < target) {
                    left++;
                } else {
                    right--;
                }
            }
        }

        return result;
    }
}