import speedtest

test = speedtest.Speedtest()
download = test.download()
upload = test.upload()
ping = test.results.ping

print(f"Download: {download / 1024 / 1024:.2f} Mbps")
print(f"Upload: {upload / 1024 / 1024:.2f} Mbps")
print(f"Ping: {ping} ms")