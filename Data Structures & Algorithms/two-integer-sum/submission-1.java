class Solution {
    public int[] twoSum(int[] nums, int target) {
        Arrays.sort(nums);

        int left = 0;
        int right = nums.length - 1;
        int[] a = new int[2];
        while (left <= right)
        {
            // if the sum of left + right is greater than the target then move right - 1 to decrease the value of the sum
            if(nums[left] + nums[right] > target)
            {
                right--;
            }
            // if its smaller increase left
            if(nums[left] + nums[right] < target)
            {
                left++;
            }
            if(nums[left]+nums[right] == target)
            {
                a[0] = left;
                a[1] = right;
                return a;
            }
        }
        return a;
    }
}
