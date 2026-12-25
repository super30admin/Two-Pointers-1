// Approach: Move the shorter of two pointers inward until they meet, tracking the largest area.
// Time Complexity: O(n) — each pointer traverses the array at most once.
// Space Complexity: O(1) — only pointer and area variables are used.
class Solution {
    public int maxArea(int[] height) {
        if (height == null || height.length < 2) {
            return 0;
        }

        int left = 0;
        int right = height.length - 1;
        int maxWater = 0;

        while (left < right) {
            int currentArea = Math.min(height[left], height[right]) * (right - left);
            maxWater = Math.max(maxWater, currentArea);

            if (height[left] < height[right]) {
                left++;
            } else {
                right--;
            }
        }

        return maxWater;
    }
}