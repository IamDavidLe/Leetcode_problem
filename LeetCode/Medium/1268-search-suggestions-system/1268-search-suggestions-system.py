class Solution:
    def suggestedProducts(self, products: list[str], searchWord: str) -> list[list[str]]:
        products.sort()
        res = []
        curr_str = ""

        for word in searchWord:
            curr_str += word
            level = []
            for product in products:
                if curr_str in product[:len(curr_str)] and len(level) < 3:
                    level.append(product)
                
                if len(level) == 3:
                    break

            res.append(level)
        
        return res