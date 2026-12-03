import hashlib

message1 = "Hello"
message2 = "hello"
message3 = "Hello"

encoded_message1 = message1.encode("utf-8")
encoded_message2 = message2.encode("utf-8")
encoded_message3 = message3.encode("utf-8")


hashed_message1 = hashlib.sha256(encoded_message1)
hashed_message2 = hashlib.sha256(encoded_message2)
hashed_message3 = hashlib.sha256(encoded_message3)

print(hashed_message1.hexdigest())
print(hashed_message2.hexdigest())
print(hashed_message3.hexdigest())

print(len(hashed_message1.hexdigest()))

print((hashed_message1.hexdigest() == hashed_message2.hexdigest()))
print((hashed_message1.hexdigest() == hashed_message3.hexdigest()))

