if __name__ == '__main__':
    records=[]

    for _ in range(int(input())):
        name = input()
        score = float(input())

        records.append([name,score])

    grade = sorted(set(data[1] for data in records))
    second_lowest = grade[1]

    names = sorted(
            data[0]
            for data in records
            if second_lowest == data[1]
        )
    
    for name in names:
        print(name)


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna