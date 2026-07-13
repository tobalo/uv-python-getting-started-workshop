import torch


def select_device() -> torch.device:
    if torch.cuda.is_available():
        return torch.device("cuda")
    if torch.backends.mps.is_available():
        return torch.device("mps")
    return torch.device("cpu")


def main() -> None:
    device = select_device()
    left = torch.tensor([[1.0, 2.0], [3.0, 4.0]], device=device)
    right = torch.tensor([[5.0, 6.0], [7.0, 8.0]], device=device)
    result = left @ right

    print(f"PyTorch version: {torch.__version__}")
    print(f"Selected device: {device}")
    print("Matrix multiplication result:")
    print(result)


if __name__ == "__main__":
    main()
