import os
import torch
import torch.nn as nn
import torch.optim as optim
import transformers
from transformers import AlbertTokenizer, AlbertModel

max_length = 150

tokenizer = AlbertTokenizer.from_pretrained(
    "albert-base-v2",
    cache_dir="/models"
)

model = AlbertModel.from_pretrained(
    "albert-base-v2",
    cache_dir="/models"
)

class SimpleClassifier(nn.Module):
    def __init__(self, input_dim, num_classes):
        super(SimpleClassifier, self).__init__()
        self.fc1 = nn.Linear(input_dim, input_dim)
        self.relu1 = nn.LeakyReLU(0.2)
        self.dropout1 = nn.Dropout(0.6)
        self.fc2 = nn.Linear(input_dim, input_dim)
        self.relu2 = nn.LeakyReLU(0.2)
        self.dropout2 = nn.Dropout(0.6)
        self.fc3 = nn.Linear(input_dim, num_classes)

    def forward(self, x):
        x = self.fc1(x)
        x = self.relu1(x)
        x = self.dropout1(x)
        x = self.fc2(x)
        x = self.relu2(x)
        x = self.dropout2(x)
        x = self.fc3(x)

        return x

model_classifier = SimpleClassifier(768, 2)
print(model_classifier)
model_classifier.load_state_dict(torch.load('model.pth'))
print("Model loaded from file")

def get_feature_map(text):
    inputs = tokenizer(text, return_tensors="pt", truncation=True, padding=True, max_length=max_length)
    with torch.no_grad():
        outputs = model(**inputs)
    # Using the mean of the last hidden states as the feature map
    result = outputs.last_hidden_state.mean(dim=1).squeeze()
    return result

def get_prediction(text):
    fm = get_feature_map(text)

    fm_tensor = fm.clone().detach().unsqueeze(0)

    model_classifier.eval()

    with torch.no_grad():
        output = model_classifier(fm_tensor)
        _, predicted_class = torch.max(output.data, 1)

    if predicted_class.item() == 0:
        sentiment = "negative"
    else:
        sentiment = "positive"

    print(f"The predicted sentiment for the text is: {sentiment}")

    return sentiment