# Data (not included)

The recordings and log sheet are synthetic data supplied with the Torodo internship kit. They are not redistributed here.

To run the project, copy these from the kit into this folder:

```
data/
├── loom_recordings_sep2026.csv
└── wav/            # 223 files, lv_XXXX.wav
```

Alternatively, set the `LOOM_KIT` environment variable to the folder that holds them.

| Log column | Meaning |
|---|---|
| recording_id, file | ID and WAV path |
| loom_id, hall | 24 looms, 8 in each of 3 halls |
| recorded_on, recorded_at | date and time (mixed formats, not used) |
| technician_label | condition as typed, many spellings |
| note | free text, never a model input |

WAV files are mono, 16-bit, 2 seconds, at 2000 or 4000 Hz. 4096 counts equal 1 g.
