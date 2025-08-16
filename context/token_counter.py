import marimo

__generated_with = "0.13.15"
app = marimo.App(width="medium")


@app.cell
def _():
    from pathlib import Path

    def count_tokens(text):
        """
        Count tokens in the given text.
    
        Args:
            text (str): Text content to analyze
        
        Returns:
            int: Number of tokens
        """
        return len(text.split())

    def main():
        """
        Load file and count tokens.
        """
        file_path = input("Enter the path to your .txt file: ")
        file = Path(file_path)

        try:
            with open(file_path, 'r', encoding='utf-8') as file:
                text = file.read()
            token_count = count_tokens(text)
            print(f"Number of tokens in '{file_path}': {token_count}")
        
        except FileNotFoundError:
            print(f"Error: File '{file_path}' not found.")
        except Exception as e:
            print(f"Error reading file: {e}")

    if __name__ == "__main__":
        main()
    return


if __name__ == "__main__":
    app.run()
