from couputercls import ComputerBuilder

# Builder pattern: chain the setter methods to configure optional parts
pc1 = (ComputerBuilder("16GB", "Intel i7")
       .gpu("RTX 4060")
       .storage("1TB SSD")
       .wifi("WiFi 6")
       .ports("USB-C, HDMI")
       .build())

pc2 = (ComputerBuilder("8GB", "AMD Ryzen 5")
       .storage("512GB SSD")
       .build())

print(pc1)
print()
print(pc2)
