// Trim the first N seconds of any audio/video file AVFoundation can read (m4a, mp3, mp4, DASH m4a)
// to an .m4a. Convert to WAV afterwards if needed: afconvert -f WAVE -d LEI16@44100 in.m4a out.wav
// Usage: swift trim_audio.swift <input> <output.m4a> <seconds> [startSeconds]
import AVFoundation

let a = CommandLine.arguments
guard a.count >= 4, let dur = Double(a[3]) else {
    print("usage: swift trim_audio.swift <input> <output.m4a> <seconds> [startSeconds]"); exit(1)
}
let start = a.count > 4 ? (Double(a[4]) ?? 0) : 0
let asset = AVURLAsset(url: URL(fileURLWithPath: a[1]))
guard let ex = AVAssetExportSession(asset: asset, presetName: AVAssetExportPresetAppleM4A) else {
    print("cannot create export session"); exit(1)
}
ex.outputURL = URL(fileURLWithPath: a[2])
ex.outputFileType = .m4a
ex.timeRange = CMTimeRange(start: CMTime(seconds: start, preferredTimescale: 600),
                           duration: CMTime(seconds: dur, preferredTimescale: 600))
let sem = DispatchSemaphore(value: 0)
ex.exportAsynchronously { sem.signal() }
sem.wait()
print(ex.status == .completed ? "ok: \(a[2])" : "failed: \(String(describing: ex.error))")
