"""GNN-based fraud ring detection model"""
import torch
import torch.nn as nn
import numpy as np
from torch.optim import Adam
import pickle


class GNNFraudDetector(nn.Module):
    """Graph Neural Network for detecting fraud rings"""

    def __init__(self, input_dim=10, hidden_dim=64, output_dim=2):
        super().__init__()
        self.input_dim = input_dim
        self.hidden_dim = hidden_dim
        self.output_dim = output_dim

        # GCN-style layers
        self.fc1 = nn.Linear(input_dim, hidden_dim)
        self.fc2 = nn.Linear(hidden_dim, hidden_dim)
        self.fc3 = nn.Linear(hidden_dim, output_dim)

        self.relu = nn.ReLU()
        self.dropout = nn.Dropout(0.3)

    def forward(self, x, adj=None):
        """Forward pass through GNN"""
        x = self.fc1(x)
        x = self.relu(x)
        x = self.dropout(x)

        x = self.fc2(x)
        x = self.relu(x)
        x = self.dropout(x)

        x = self.fc3(x)
        return x

    def train_model(self, X_train, y_train, epochs=50, batch_size=32, lr=0.001):
        """Train the GNN model"""
        optimizer = Adam(self.parameters(), lr=lr)
        criterion = nn.CrossEntropyLoss()

        X_train = torch.FloatTensor(X_train)
        y_train = torch.LongTensor(y_train)

        for epoch in range(epochs):
            optimizer.zero_grad()

            # Forward pass
            output = self.forward(X_train)
            loss = criterion(output, y_train)

            # Backward pass
            loss.backward()
            optimizer.step()

            if (epoch + 1) % 10 == 0:
                print(f"Epoch {epoch+1}/{epochs}, Loss: {loss.item():.4f}")

        return self

    def predict(self, X):
        """Predict fraud probability"""
        self.eval()
        with torch.no_grad():
            X = torch.FloatTensor(X)
            output = self.forward(X)
            probs = torch.softmax(output, dim=1)
            return probs[:, 1].numpy()  # Probability of fraud

    def predict_batch(self, X_batch):
        """Predict on batch"""
        return self.predict(X_batch)

    def save(self, filepath):
        """Save model to file"""
        torch.save(self.state_dict(), filepath)
        print(f"Model saved to {filepath}")

    def load(self, filepath):
        """Load model from file"""
        self.load_state_dict(torch.load(filepath))
        print(f"Model loaded from {filepath}")
        return self


if __name__ == "__main__":
    # Test
    model = GNNFraudDetector(input_dim=10, hidden_dim=64)
    X_dummy = np.random.randn(100, 10)
    y_dummy = np.random.randint(0, 2, 100)

    model.train_model(X_dummy, y_dummy, epochs=5)
    predictions = model.predict(X_dummy[:10])
    print("Predictions:", predictions)
