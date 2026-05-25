

class Solution {
    public boolean hasDuplicate(int[] nums) {

        Set<Integer> newHash = new HashSet<>();

        for(int i = 0; i < nums.length; i++){

            int x = nums[i];

            if (newHash.contains(x)){
                return true;
            }

            newHash.add(x);
        }

        return false;
        
    }
}