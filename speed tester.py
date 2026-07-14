"""PROJECT: internet speed tester
DESCRIPTION:
this script measures your network connection's ping (latency)'
download speed' and upload speed in Mbps by using the "speedtest-cli" library.
"""
import speedtest

def test_speed():
    st = speedtest.Speedtest()
    st.get_best_server()

    print("Measuring download speed...")
    download = st.download() / 1_000_000  # bits/s → Mbps
    print("Measuring upload speed...")
    upload = st.upload() / 1_000_000      # bits/s → Mbps
    ping = st.results.ping

    print(f"Ping: {ping:.2f} ms")
    print(f"Download: {download:.2f} Mbps")
    print(f"Upload: {upload:.2f} Mbps")

if __name__ == "__main__":
    test_speed()

