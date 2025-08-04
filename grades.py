# read scores from the text file
def read_scores(filename):
    scores = []
    with open(filename, 'r') as file:
        for line in file:
            name, score = line.strip().split(',')
            scores.append((name, int(score)))
    return scores

# calculate average score
def calculate_average(scores):
    total = sum(score for _, score in scores)
    return total / len(scores)

# write report to a file
def write_report(scores, average):
    with open('report.txt', 'w') as file:
        file.write("Test Results\n")
        file.write("=============================\n\n")
        for name, score in scores:
            file.write(f"{name}: {score}\n")
        file.write(f"\nClass Average: {average:.2f}")

# main program
scores = read_scores('scores.txt')
average = calculate_average(scores)
write_report(scores, average)
print("report generated in 'report.txt'!")
