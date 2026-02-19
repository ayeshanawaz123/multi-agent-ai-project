from agents import generate_data, plot_map

def main():
    print("Generating locations...")
    df = generate_data()
    print(df)

    print("Creating map...")
    plot_map(df)

    print("Map saved as saved_map.png")

if __name__ == "__main__":
    main()
