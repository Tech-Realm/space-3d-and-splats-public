# Evidence: splat-capture-to-web-viewer

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check splat-capture-to-web-viewer`.

## Checks

```yaml
checks:
  - name: frames-from-video
    run: "rm -rf out && mkdir -p out && ffmpeg -hide_banner -loglevel error -f lavfi -i testsrc2=size=640x360:rate=30 -t 4 out/clip.mp4 && bash code/extract_frames.sh out/clip.mp4 out/frames 3"
    timeout: 120
    expect_regex: "^(1[0-9]|[2-9][0-9])\\s*$"
  - name: scripts-parse
    run: "bash -n code/sfm.sh && echo ok"
    expect_stdout: "ok"
  - name: splat-viewer-loads
    run: "python3 code/check_splat_viewer.py"
    timeout: 180
    expect_stdout: "splat viewer ok"
    network: true
rubric:
  - "Real splat looks right from the capture path on desktop and phone."
  - "Viewer limits keep visitors where the splat is good."
```

## Version 1.0.0: 4 of 4 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T10:10:32 | vast-4090 | default | darwin-a8f040c2 | PASS | 6.2 |
| 2026-12-04T18:07:45 | vast-4090 | default | darwin-a8f040c2 | PASS | 10.09 |
| 2026-12-04T18:07:51 | vast-4090 | default | darwin-a8f040c2 | PASS | 6.16 |
| 2026-12-04T18:07:57 | vast-4090 | default | darwin-a8f040c2 | PASS | 5.76 |

