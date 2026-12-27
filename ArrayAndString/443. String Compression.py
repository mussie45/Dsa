class Solution(object):
    def compress(self, chars):
        write = 0
        i = 0
        while i < len(chars):
            cur = chars[i]
            count = 0
            while i < len(chars) and chars[i] == cur:
                count += 1
                i += 1
            chars[write] = cur
            write += 1
            print(chars)
            if count > 1:
                for digit in str(count):
                    chars[write] = digit
                    write += 1
        return write
