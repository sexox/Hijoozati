# GOAL X — Dark Frosted Glass

Android project for GOAL X, using the Dark Frosted Glass visual direction. The existing Kotlin Android Views implementation and local SQLite booking/tournament logic are retained. The supplied Compose visual concept was translated to the existing Views architecture for compatibility.

The source activity is stored as a gzip-compressed Base64 payload and restored by the repository's GitHub Actions workflow before the Gradle build. The project uses JDK 17, Gradle 8.7, Android Gradle Plugin 8.6.1, Kotlin 2.0.21 and compile SDK 35.

The visual glass effect is implemented with translucent gradients, borders and elevation; it is not true backdrop blur.
