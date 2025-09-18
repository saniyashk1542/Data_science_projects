import numpy as np
def get_data():
    rows=[]
    print("Enter data row wise seprated by comas(,) type 'done' if finished")
    while True:
        line =input("Row:")
        if line.lower()=="done":
            break
        try:
            row=[float(x) for x in line.split(',')]
            rows.append(row)
        except ValueError:
            print("⚠️ Invalid input. Please enter numbers separated by commas.")
    return np.array(rows)
def show_menu():
    print("\n📊 Choose an operation:")
    print("1. Show column-wise statistics")
    print("2. Normalize data (z-score)")
    print("3. Show correlation matrix")
    print("4. Exit")

def column_stats(data):
    print("\n📈 Column-wise Statistics:")
    print(f"Mean   : {data.mean(axis=0)}")
    print(f"Median : {np.median(data, axis=0)}")
    print(f"Std Dev: {data.std(axis=0)}")
    print(f"Min    : {data.min(axis=0)}")
    print(f"Max    : {data.max(axis=0)}")
    print(f"Range  : {np.ptp(data, axis=0)}")
    print(f"Sum    : {data.sum(axis=0)}")
def normalization(data):
    mean =data.mean(axis=0)
    std=data.std(axis=0)
    normalized=(data-std)/mean
    print("\n🔄 Normalized Data:\n", normalized)
def correlation_coeff(data):
    corr_matrics=np.corrcoef(data,rowvar=False)
    print("\n🔗 Correlation Matrix:\n", corr_matrics)

data =get_data()
if data.size==0:
    print("⚠️ No data entered. Exiting.")
else:
    while True:
        show_menu()
        choice = input("Enter your choice (1-4): ")
        if choice == '1':
            column_stats(data)
        elif choice == '2':
            normalization(data)
        elif choice == '3':
            correlation_coeff(data)
        elif choice == '4':
            print("👋 Exiting. See you next time!")
            break
        else:
            print("❌ Invalid choice. Please select 1–4.")

