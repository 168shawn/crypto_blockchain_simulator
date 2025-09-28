import hashlib
import datetime

class Block:
    def __init__(self, index, timestamp, data, previous_hash):
        self.index = index
        self.timestamp = timestamp
        self.data = data
        self.previous_hash = previous_hash
        self.hash = self.calculate_hash()

    def calculate_hash(self):
        sha = hashlib.sha256()
        sha.update(str(self.index).encode('utf-8') +
                   str(self.timestamp).encode('utf-8') +
                   str(self.data).encode('utf-8') +
                   str(self.previous_hash).encode('utf-8'))
        return sha.hexdigest()

class Blockchain:
    def __init__(self):
        self.chain = [self.create_genesis_block()]

    def create_genesis_block(self):
        return Block(0, datetime.datetime.now(), "Genesis Block", "0")

    def get_latest_block(self):
        return self.chain[-1]

    def add_block(self, new_block):
        new_block.previous_hash = self.get_latest_block().hash
        new_block.hash = new_block.calculate_hash()
        self.chain.append(new_block)

    def is_chain_valid(self):
        for i in range(1, len(self.chain)):
            current_block = self.chain[i]
            previous_block = self.chain[i-1]

            if current_block.hash != current_block.calculate_hash():
                return False

            if current_block.previous_hash != previous_block.hash:
                return False
        return True

# 範例使用
if __name__ == "__main__":
    my_blockchain = Blockchain()
    print("創建第一個區塊...")
    my_blockchain.add_block(Block(1, datetime.datetime.now(), {"amount": 4}, ""))

    print("創建第二個區塊...")
    my_blockchain.add_block(Block(2, datetime.datetime.now(), {"amount": 10}, ""))

    print("創建第三個區塊...")
    my_blockchain.add_block(Block(3, datetime.datetime.now(), {"amount": 7}, ""))

    print("區塊鏈是否有效?", my_blockchain.is_chain_valid())

    # 嘗試篡改區塊鏈
    print("\n嘗試篡改區塊鏈...")
    my_blockchain.chain[1].data = {"amount": 5000} # 篡改數據
    my_blockchain.chain[1].hash = my_blockchain.chain[1].calculate_hash() # 重新計算被篡改區塊的哈希

    print("區塊鏈是否有效?", my_blockchain.is_chain_valid())

    # 顯示區塊鏈內容
    print("\n區塊鏈內容:")
    for block in my_blockchain.chain:
        print(f"Index: {block.index}")
        print(f"Timestamp: {block.timestamp}")
        print(f"Data: {block.data}")
        print(f"Previous Hash: {block.previous_hash}")
        print(f"Hash: {block.hash}")
        print("---------------------")

