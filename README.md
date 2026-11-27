# Multistream bandwidth calculator

How much **upload speed** do you need to live stream to one platform, or to YouTube, Twitch, Facebook and others at the same time? This repo is the arithmetic behind the free web calculator, as a small dependency-free Python script you can run or copy.

## The formulas

| What | Formula |
|---|---|
| One encoded stream | (video kbps + audio kbps) / 1000 = Mbps |
| Sending to each platform yourself (OBS multiple outputs, several encoders) | one stream x number of platforms |
| Sending once to a cloud relay | one stream (the relay makes the copies) |
| Recommended upload | needed x (1 + headroom), 30% headroom by default |
| Data uploaded per hour | Mbps x 0.45 GB (1 Mbps for 3,600 s = 3,600 megabits = 450 MB) |

Not included: protocol overhead (RTMP/SRT headers, SRT retransmissions on lossy networks), other traffic on your connection, and each platform's own bitrate limits. The headroom is there to cover overhead; measure your real, sustained upload at the time you usually stream.

## Worked examples (3 platforms, 128 kbps audio)

| Video bitrate | One stream | Direct to 3 platforms | Through a relay | Data per hour, one stream |
|---|---|---|---|---|
| 3,000 kbps | 3.1 Mbps | 9.4 Mbps | 3.1 Mbps | about 1.4 GB |
| 4,500 kbps | 4.6 Mbps | 13.9 Mbps | 4.6 Mbps | about 2.1 GB |
| 6,000 kbps | 6.1 Mbps | 18.4 Mbps | 6.1 Mbps | about 2.8 GB |

These are arithmetic results, not measurements of any connection or service.

## Usage

```bash
python3 bandwidth.py --video 6000 --audio 128 --destinations 3 --headroom 0.3
```

```
One stream: 6.1 Mbps (about 2.8 GB uploaded per hour)
Sending to 3 platforms yourself: 18.4 Mbps needed, about 23.9 Mbps recommended
Sending once to a relay: 6.1 Mbps needed, about 8.0 Mbps recommended
```

Or import it:

```python
from bandwidth import plan
plan(video_kbps=4500, audio_kbps=128, destinations=3)
# {'one_stream_mbps': 4.6, 'direct_mbps': 13.9, 'direct_recommended_mbps': 18.0, 'relay_mbps': 4.6, ...}
```

## Picking a video bitrate

Start from what your platforms publish (YouTube, Twitch and Facebook each document recommended bitrates per resolution and frame rate), then check it against your upload. The OBS Project's own troubleshooting guide suggests a video bitrate of about 75% of your total upload speed as a starting point, and YouTube recommends leaving about 20% of room. If OBS shows *Dropped Frames (Network)*, lower the bitrate first.

## Web version

The same calculator with presets and an explanation of each step, running entirely in your browser: [multistreamingplatform.com/tools/multistream-bandwidth-calculator](https://multistreamingplatform.com/tools/multistream-bandwidth-calculator)

Maintained by Multistream Platform LLC (Anchorage, Alaska), which runs a cloud multistreaming relay. Issues and pull requests are welcome.

## License

MIT
