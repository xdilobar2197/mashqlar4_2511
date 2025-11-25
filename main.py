# mashqlar4_2511

# 4 - masala
nums = [15, 5, 14, 70, 29, 25, 35, 7, 140]

natija = list(filter(lambda x: x % 5 == 0 and x % 7 == 0, nums))


# 5 - masala
nums = [105, 50, 14, 701, 2900, 25, 10, 790]

natija = list(filter(lambda x: str(x).endswith("0"), nums))


# 6 - masala
roy = ["itparkdagi", "dasturbek", "professional", "bolalar", "mayli", "qizlar"]

natija = list(filter(lambda w: len(w) % 2 == 0, roy))
