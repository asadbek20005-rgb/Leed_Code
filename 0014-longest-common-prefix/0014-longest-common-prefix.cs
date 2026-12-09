public class Solution {
    public string LongestCommonPrefix(string[] strs) {
        string smallest_word = strs[0];
        string result = "";
        foreach(var word in strs){
            if(smallest_word.Length > word.Length){
                smallest_word = word;
            }
        }


        for(int i = 0; i < smallest_word.Length; i++){
            for(int j =0; j < strs.Length; j++){
                if(smallest_word[i] != strs[j][i]){
                    return result;
                }
            }
            result+=smallest_word[i];
        }

        return result;
    }
}