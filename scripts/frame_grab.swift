// Grab one exact frame from a video file as PNG (no ffmpeg needed).
// Usage: swift frame_grab.swift <video> <seconds> <out.png>
import AVFoundation
import AppKit

let args = CommandLine.arguments
guard args.count == 4, let secs = Double(args[2]) else {
    print("usage: swift frame_grab.swift <video> <seconds> <out.png>"); exit(1)
}
let asset = AVURLAsset(url: URL(fileURLWithPath: args[1]))
let gen = AVAssetImageGenerator(asset: asset)
gen.requestedTimeToleranceBefore = .zero
gen.requestedTimeToleranceAfter = .zero
let cg = try gen.copyCGImage(at: CMTime(seconds: secs, preferredTimescale: 600), actualTime: nil)
let rep = NSBitmapImageRep(cgImage: cg)
try rep.representation(using: .png, properties: [:])!.write(to: URL(fileURLWithPath: args[3]))
print("wrote \(args[3])")
