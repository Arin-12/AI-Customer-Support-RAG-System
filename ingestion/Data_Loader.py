import pandas as pd

def load_and_prepare_data(file_path):

    data = pd.read_csv(file_path)

    # Drop rows with missing values
    data = data.dropna(subset=['question', 'answer'])

    docs = []

    for _, row in data.iterrows():
        question = str(row['question']).strip()
        answer = str(row['answer']).strip()
        category = str(row['category']).strip()

        text = f"Question: {question}. Answer: {answer}"

        docs.append({
            "text": text,
            "category": category
        })

    return docs


# docs = load_and_prepare_data('Data/Customer_Support_Data_Set.csv')

# print(docs[:2])
