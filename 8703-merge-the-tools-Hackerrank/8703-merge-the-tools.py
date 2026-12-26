def merge_the_tools(string, k):
    for i in range(0,len(string),k):
        chunk = string[i:i+k]
        
        seen = ""
        
        for ch in chunk:
            if ch not in seen :
                seen += ch
        print(seen)
    
    



# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna