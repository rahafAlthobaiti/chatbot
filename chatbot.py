def run_bot():
    print("🤖: مرحباً! أنا بوت بسيط.")
    name = input("🤖: ما اسمك؟\n👤: ")
    
    print(f"🤖: أهلاً {name}، كيف حالك اليوم؟")
    feeling = input("👤: ")

    print(f"🤖: جميل! أنا سعيد لأنك قلت: \"{feeling}\".")

    question = input("🤖: هل تحب البرمجة؟\n👤: ")

    if "نعم" in question or "اي" in question:
        print("🤖: رائع! البرمجة ممتعة جدًا ✨")
    else:
        print("🤖: لا بأس، ربما تعجبك لاحقًا 😊")

    print("🤖: سعدت بالدردشة معك!")

run_bot()
