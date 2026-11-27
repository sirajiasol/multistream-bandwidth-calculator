#!/usr/bin/env python3
"""Upload bandwidth for live streaming to one or more platforms.

Same arithmetic as https://multistreamingplatform.com/tools/multistream-bandwidth-calculator
  one stream (Mbps)   = (video kbps + audio kbps) / 1000
  direct to N places  = one stream x N
  through a relay     = one stream (the relay makes the copies)
  recommended         = needed x (1 + headroom)
  data per hour (GB)  = Mbps x 0.45   (1 Mbps for 3,600 s = 450 MB, decimal)
Protocol overhead (RTMP/SRT headers, SRT retransmits) is not included; the headroom covers it.
"""
import argparse

def plan(video_kbps: float, audio_kbps: float, destinations: int, headroom: float = 0.30) -> dict:
    if video_kbps <= 0 or audio_kbps < 0 or destinations < 1 or headroom < 0:
        raise ValueError("bitrates must be positive, destinations >= 1, headroom >= 0")
    one = (video_kbps + audio_kbps) / 1000
    direct = one * destinations
    return {
        "one_stream_mbps": round(one, 1),
        "direct_mbps": round(direct, 1),
        "direct_recommended_mbps": round(direct * (1 + headroom), 1),
        "relay_mbps": round(one, 1),
        "relay_recommended_mbps": round(one * (1 + headroom), 1),
        "gb_per_hour_per_stream": round(one * 0.45, 1),
    }

if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--video", type=float, default=4500, help="video bitrate in kbps (default 4500)")
    ap.add_argument("--audio", type=float, default=128, help="audio bitrate in kbps (default 128)")
    ap.add_argument("--destinations", type=int, default=3, help="number of platforms (default 3)")
    ap.add_argument("--headroom", type=float, default=0.30, help="safety margin, 0.30 = 30%% (default)")
    a = ap.parse_args()
    r = plan(a.video, a.audio, a.destinations, a.headroom)
    print(f"One stream: {r['one_stream_mbps']} Mbps (about {r['gb_per_hour_per_stream']} GB uploaded per hour)")
    print(f"Sending to {a.destinations} platforms yourself: {r['direct_mbps']} Mbps needed, about {r['direct_recommended_mbps']} Mbps recommended")
    print(f"Sending once to a relay: {r['relay_mbps']} Mbps needed, about {r['relay_recommended_mbps']} Mbps recommended")
