# Totals

```
{
 "videos": 11,
 "duration_s": 118.32,
 "frames": 3956,
 "processing_s": 1807.68,
 "object_tracks": 77,
 "short_tracks": 37,
 "acquisitions": 53,
 "transfers": 9,
 "releases": 0,
 "start_state_acquisitions": 18,
 "trajectory_observations": 2639,
 "overall_fps": 2.19,
 "models_seen": [
  "yolo11m.pt @ conf 0.15",
  "yolo11m.pt @ conf 0.25",
  "yolo11n.pt @ conf 0.2",
  "yolo11s.pt @ conf 0.15",
  "yolo11s.pt @ conf 0.2",
  "yolo11s.pt @ conf 0.25",
  "yolov8s-worldv2.pt @ conf 0.2",
  "yolov8s-worldv2.pt @ conf 0.25"
 ]
}
```

## Per-video overview

| Video | Frames | Dur (s) | FPS | Proc (s) | Person trk | Object trk | Short trk (<0.3 s) | Obj. frames % | Acq | Trans | Rel | Start-state acq |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1_1ReZIMmD_8E_cut.mp4 | 910 | 36.4 | 2.28 | 398.38 | 17 | 0 | 0 | 0.0 | 0 | 0 | 0 | 0 |
| 2_ 1ReZIMmD_8E_cut.mp4 | 307 | 12.28 | 2.34 | 131.47 | 8 | 0 | 0 | 0.0 | 0 | 0 | 0 | 0 |
| 3_1ReZIMmD_8E_cut.mp4 | 765 | 30.6 | 2.31 | 331.63 | 95 | 11 | 4 | 22.61 | 5 | 1 | 0 | 0 |
| DJI_20261116112400_0211_D.MP4 | 306 | 5.11 | 2.65 | 115.56 | 2 | 1 | 0 | 23.2 | 1 | 0 | 0 | 1 |
| DJI_20261116112415_0212_D.MP4 | 365 | 6.09 | 1.93 | 189.57 | 3 | 20 | 15 | 55.62 | 10 | 0 | 0 | 2 |
| DJI_20261116112453_0213_D.MP4 | 390 | 6.51 | 2.07 | 188.49 | 4 | 12 | 5 | 75.9 | 8 | 3 | 0 | 4 |
| DJI_20261116112629_0214_D.MP4 | 277 | 4.62 | 2.33 | 118.89 | 2 | 6 | 4 | 30.32 | 3 | 0 | 0 | 1 |
| DJI_20261116112659_0215_D.MP4 | 267 | 4.45 | 1.27 | 210.72 | 2 | 19 | 8 | 100.0 | 18 | 2 | 0 | 7 |
| IMG_2886.mp4 | 119 | 3.95 | 1.56 | 76.18 | 2 | 1 | 0 | 70.59 | 1 | 1 | 0 | 0 |
| IMG_2888.mp4 | 99 | 3.29 | 3.94 | 25.1 | 2 | 4 | 1 | 100.0 | 4 | 1 | 0 | 2 |
| IMG_2889.mp4 | 151 | 5.02 | 6.96 | 21.69 | 2 | 3 | 0 | 73.51 | 3 | 1 | 0 | 1 |

## Possession states (% of trajectory observations)

| Video | Observations | Held | Unheld | Ambiguous | Unknown |
|---|---|---|---|---|---|
| 1_1ReZIMmD_8E_cut.mp4 | 0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2_ 1ReZIMmD_8E_cut.mp4 | 0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 3_1ReZIMmD_8E_cut.mp4 | 173 | 46.2 | 2.3 | 50.9 | 0.6 |
| DJI_20261116112400_0211_D.MP4 | 71 | 100.0 | 0.0 | 0.0 | 0.0 |
| DJI_20261116112415_0212_D.MP4 | 343 | 53.1 | 32.9 | 0.0 | 14.0 |
| DJI_20261116112453_0213_D.MP4 | 628 | 61.3 | 27.9 | 9.6 | 1.3 |
| DJI_20261116112629_0214_D.MP4 | 89 | 100.0 | 0.0 | 0.0 | 0.0 |
| DJI_20261116112659_0215_D.MP4 | 985 | 92.0 | 0.3 | 0.8 | 6.9 |
| IMG_2886.mp4 | 84 | 86.9 | 0.0 | 0.0 | 13.1 |
| IMG_2888.mp4 | 134 | 84.3 | 0.0 | 15.7 | 0.0 |
| IMG_2889.mp4 | 132 | 92.4 | 0.0 | 7.6 | 0.0 |

## Track quality

| Video | Track classes | Class-flip IDs | Duplicate-acquisition suspects |
|---|---|---|---|
| 1_1ReZIMmD_8E_cut.mp4 | {} | [] | [] |
| 2_ 1ReZIMmD_8E_cut.mp4 | {} | [] | [] |
| 3_1ReZIMmD_8E_cut.mp4 | {'bottle': 5, 'book': 6} | [] | [] |
| DJI_20261116112400_0211_D.MP4 | {'bottle': 1} | [] | [] |
| DJI_20261116112415_0212_D.MP4 | {'bottle': 13, 'cup': 5, 'handbag': 2} | ['35', '36', '37'] | [[23, 26, 2, 2.352, 2.486], [31, 33, 2, 2.986, 3.27], [37, 39, 1, 4.137, 4.288]] |
| DJI_20261116112453_0213_D.MP4 | {'bottle': 8, 'cup': 2, 'book': 1, 'handbag': 1} | ['11', '15', '2', '3'] | [[15, 18, 1, 2.002, 2.369], [18, 19, 1, 2.369, 2.836]] |
| DJI_20261116112629_0214_D.MP4 | {'bottle': 6} | [] | [] |
| DJI_20261116112659_0215_D.MP4 | {'bottle': 19} | [] | [[3, 4, 1, 0.0, 0.0], [4, 5, 1, 0.0, 0.0], [5, 6, 1, 0.0, 0.0], [7, 8, 2, 0.067, 0.267], [8, 11, 2, 0.267, 0.684], [11, 13, 2, 0.684, 1.034], [13, 15, 2, 1.034, 1.201], [16, 17, 1, 1.435, 1.451], [17, 18, 1, 1.451, 1.502], [21, 22, 1, 2.135, 2.186], [22, 24, 1, 2.186, 2.236], [24, 27, 1, 2.236, 2.369]] |
| IMG_2886.mp4 | {'bottle': 1} | [] | [] |
| IMG_2888.mp4 | {'bottle': 4} | [] | [[3, 4, 1, 0.0, 0.0]] |
| IMG_2889.mp4 | {'bottle': 3} | [] | [] |

## Events

**1_1ReZIMmD_8E_cut.mp4**

_no events_

**2_ 1ReZIMmD_8E_cut.mp4**

_no events_

**3_1ReZIMmD_8E_cut.mp4**

| Obj | Class | Type | From | To | t (s) | Confirmed (s) | Start state |
|---|---|---|---|---|---|---|---|
| 82 | book | acquisition | None | 2 | 13.96 | 14.04 |  |
| 82 | book | transfer | 2 | 70 | 15.28 | 15.36 |  |
| 115 | book | acquisition | None | 70 | 17.56 | 17.64 |  |
| 137 | book | acquisition | None | 70 | 19.68 | 19.76 |  |
| 179 | book | acquisition | None | 70 | 23.16 | 23.24 |  |
| 230 | bottle | acquisition | None | 51 | 27.32 | 27.4 |  |

**DJI_20261116112400_0211_D.MP4**

| Obj | Class | Type | From | To | t (s) | Confirmed (s) | Start state |
|---|---|---|---|---|---|---|---|
| 3 | bottle | acquisition | None | 2 | 0.0 | 0.05 | yes |

**DJI_20261116112415_0212_D.MP4**

| Obj | Class | Type | From | To | t (s) | Confirmed (s) | Start state |
|---|---|---|---|---|---|---|---|
| 3 | bottle | acquisition | None | 1 | 0.0 | 0.05 | yes |
| 5 | bottle | acquisition | None | 2 | 0.25 | 0.3 | yes |
| 16 | bottle | acquisition | None | 1 | 2.152 | 2.202 |  |
| 23 | bottle | acquisition | None | 2 | 2.352 | 2.402 |  |
| 26 | bottle | acquisition | None | 2 | 2.486 | 2.536 |  |
| 29 | bottle | acquisition | None | 1 | 2.636 | 2.686 |  |
| 31 | bottle | acquisition | None | 2 | 2.986 | 3.036 |  |
| 33 | bottle | acquisition | None | 2 | 3.27 | 3.32 |  |
| 37 | bottle | acquisition | None | 1 | 4.137 | 4.188 |  |
| 39 | bottle | acquisition | None | 1 | 4.288 | 4.338 |  |

**DJI_20261116112453_0213_D.MP4**

| Obj | Class | Type | From | To | t (s) | Confirmed (s) | Start state |
|---|---|---|---|---|---|---|---|
| 2 | bottle | acquisition | None | 5 | 0.0 | 0.05 | yes |
| 3 | cup | acquisition | None | 5 | 0.0 | 0.05 | yes |
| 2 | cup | transfer | 5 | 9 | 0.501 | 0.551 |  |
| 4 | book | acquisition | None | 9 | 0.501 | 0.551 | yes |
| 11 | bottle | acquisition | None | 9 | 0.501 | 0.551 | yes |
| 4 | book | transfer | 9 | 5 | 0.751 | 0.801 |  |
| 13 | bottle | acquisition | None | 5 | 1.084 | 1.134 |  |
| 15 | bottle | acquisition | None | 1 | 2.002 | 2.052 |  |
| 18 | bottle | acquisition | None | 1 | 2.369 | 2.419 |  |
| 4 | book | transfer | 5 | 1 | 2.502 | 2.553 |  |
| 19 | bottle | acquisition | None | 1 | 2.836 | 2.886 |  |

**DJI_20261116112629_0214_D.MP4**

| Obj | Class | Type | From | To | t (s) | Confirmed (s) | Start state |
|---|---|---|---|---|---|---|---|
| 3 | bottle | acquisition | None | 1 | 0.0 | 0.05 | yes |
| 6 | bottle | acquisition | None | 2 | 0.901 | 0.951 |  |
| 14 | bottle | acquisition | None | 1 | 3.904 | 3.954 |  |

**DJI_20261116112659_0215_D.MP4**

| Obj | Class | Type | From | To | t (s) | Confirmed (s) | Start state |
|---|---|---|---|---|---|---|---|
| 3 | bottle | acquisition | None | 1 | 0.0 | 0.05 | yes |
| 4 | bottle | acquisition | None | 1 | 0.0 | 0.05 | yes |
| 5 | bottle | acquisition | None | 1 | 0.0 | 0.05 | yes |
| 6 | bottle | acquisition | None | 1 | 0.0 | 0.05 | yes |
| 7 | bottle | acquisition | None | 2 | 0.067 | 0.117 | yes |
| 8 | bottle | acquisition | None | 2 | 0.267 | 0.317 | yes |
| 8 | bottle | transfer | 2 | 1 | 0.501 | 0.551 |  |
| 11 | bottle | acquisition | None | 2 | 0.684 | 0.734 | yes |
| 13 | bottle | acquisition | None | 2 | 1.034 | 1.084 |  |
| 15 | bottle | acquisition | None | 2 | 1.201 | 1.251 |  |
| 16 | bottle | acquisition | None | 1 | 1.435 | 1.485 |  |
| 17 | bottle | acquisition | None | 1 | 1.451 | 1.502 |  |
| 18 | bottle | acquisition | None | 1 | 1.502 | 1.552 |  |
| 15 | bottle | transfer | 2 | 1 | 1.552 | 1.602 |  |
| 21 | bottle | acquisition | None | 1 | 2.135 | 2.186 |  |
| 22 | bottle | acquisition | None | 1 | 2.186 | 2.236 |  |
| 24 | bottle | acquisition | None | 1 | 2.236 | 2.286 |  |
| 27 | bottle | acquisition | None | 1 | 2.369 | 2.419 |  |
| 29 | bottle | acquisition | None | 1 | 3.42 | 3.47 |  |
| 31 | bottle | acquisition | None | 1 | 3.921 | 3.971 |  |

**IMG_2886.mp4**

| Obj | Class | Type | From | To | t (s) | Confirmed (s) | Start state |
|---|---|---|---|---|---|---|---|
| 3 | bottle | acquisition | None | 1 | 0.764 | 0.83 |  |
| 3 | bottle | transfer | 1 | 2 | 2.291 | 2.358 |  |

**IMG_2888.mp4**

| Obj | Class | Type | From | To | t (s) | Confirmed (s) | Start state |
|---|---|---|---|---|---|---|---|
| 3 | bottle | acquisition | None | 1 | 0.0 | 0.066 | yes |
| 4 | bottle | acquisition | None | 1 | 0.0 | 0.066 | yes |
| 6 | bottle | acquisition | None | 1 | 1.296 | 1.362 |  |
| 7 | bottle | acquisition | None | 1 | 2.359 | 2.425 |  |
| 3 | bottle | transfer | 1 | 2 | 2.625 | 2.691 |  |

**IMG_2889.mp4**

| Obj | Class | Type | From | To | t (s) | Confirmed (s) | Start state |
|---|---|---|---|---|---|---|---|
| 1 | bottle | acquisition | None | 3 | 0.0 | 0.066 | yes |
| 4 | bottle | acquisition | None | 2 | 2.159 | 2.225 |  |
| 1 | bottle | transfer | 3 | 2 | 2.491 | 2.557 |  |
| 7 | bottle | acquisition | None | 2 | 3.255 | 3.321 |  |
