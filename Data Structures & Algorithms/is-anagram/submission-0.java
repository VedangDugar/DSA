class Solution {
    public boolean isAnagram(String s, String t) {

        HashMap<Character, Integer> s1 = new HashMap<>();
        HashMap<Character, Integer> t1 = new HashMap<>();

        if(s.length() != t.length()) return false;

        for (int i = 0; i < s.length(); i++){
            char a = s.charAt(i);
            char b = t.charAt(i);

            s1.put(a, s1.getOrDefault(a,0)+1);
            t1.put(b, t1.getOrDefault(b,0)+1);

        }

        return s1.equals(t1);

    }
}
