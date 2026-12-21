<img width="100%" src="./orbit.svg" alt="Mohamed Nassar · iOS developer · SwiftUI and motion">

I build iOS apps and SwiftUI tools. I like the details you can feel with your thumb, like how a header settles as you scroll or how a button springs back when you let go.

### GitHub activity

<img width="100%" src="./stats.svg" alt="GitHub contributions, active days, busiest day and original public repository count">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./snake-dark.svg">
  <img width="100%" src="./snake.svg" alt="A snake eating the squares on my GitHub contribution calendar">
</picture>

<sub>Activity over the past year · Best day counts contributions in a single day · Public repo count excludes forks · Updated daily</sub>

### Same distance, different feel

<img width="100%" src="./motion.svg" alt="Three dots travel the same distance. Linear moves at constant speed, ease-in-out slows at both ends, and spring overshoots the target before settling.">

<details>
<summary>Try these curves in SwiftUI</summary>

Tap the demo to reverse direction. These SwiftUI curves approximate the motion above.

```swift
import SwiftUI

struct MotionStudy: View {
    @State private var atEnd = false

    var body: some View {
        VStack(spacing: 20) {
            track(.cyan, .linear(duration: 1))
            track(.purple, .easeInOut(duration: 1))
            track(.orange, .spring(response: 0.55, dampingFraction: 0.55))
        }
        .padding(40)
        .contentShape(Rectangle())
        .onTapGesture { atEnd.toggle() }
    }

    func track(_ color: Color, _ curve: Animation) -> some View {
        Circle()
            .fill(color)
            .frame(width: 16, height: 16)
            .frame(maxWidth: .infinity, alignment: atEnd ? .trailing : .leading)
            .background { Capsule().fill(color.opacity(0.2)).frame(height: 2) }
            .animation(curve, value: atEnd)
    }
}

#Preview { MotionStudy() }
```


</details>

### Selected projects

| Project | What you can do with it |
| :--- | :--- |
| [ScrollAnimationKit](https://github.com/mohamedsalahnassar/ScrollAnimationKit) | Tie parallax, sticky headers, and transitions to scroll position in SwiftUI. |
| [Lottie Optimizer](https://github.com/mohamedsalahnassar/lottie-optimizer) | Find expensive layers and compare frames side by side before shipping a smaller animation. |
| [LiquidGlassKit](https://github.com/mohamedsalahnassar/LiquidGlassKit) | Add glass effects to SwiftUI views on older iOS versions. |
| [InjectableViews](https://github.com/mohamedsalahnassar/InjectableViews) | Use Swift macros to swap out views and inject dependencies. |

[Explore all my repositories →](https://github.com/mohamedsalahnassar?tab=repositories)
