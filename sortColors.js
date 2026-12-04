/**
 * @param {number[]} nums
 * @return {void} Do not return anything, modify nums in-place instead.
 */
var sortColors = function(nums) {
    let l=0;
    let r=nums.length-1;

    for(let i=0;i<=r;i++) {
        let curr = nums[i];
        if(curr === 0) {
            nums[i] = nums[l];
            nums[l] = 0;
            l++;

        } else if(curr === 2) {
            nums[i] = nums[r];
            nums[r] = 2;
            r--;
            i--
        }
    }
};