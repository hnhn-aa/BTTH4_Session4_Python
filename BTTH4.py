max_attempts = 5
lucky_number = 73
print("------------ TRÒ CHƠI ĐOÁN SỐ MAY MẮN ------------")
print("Chào mừng bạn đến với trò chơi đoán số may mắn!")
print("-" * 50)
while max_attempts > 0:
    input_number = int(input("Nhập một số từ 1 đến 100: "))
    print(f"Số lượt đoán còn lại: {max_attempts}")
    if input_number == lucky_number:
        print("Chúc mừng bạn đã trúng thưởng")
        break
    elif input_number > lucky_number:
        print("Gợi ý: Số của bạn lớn hơn số may mắn")
        print()
    else:
        print("Gợi ý: Số của bạn nhỏ hơn số may mắn")
        print()
        max_attempts -= 1
        if max_attempts == 0:
            print("Bạn đã hết lượt đoán. Chúc may mắn lần sau!")   
        