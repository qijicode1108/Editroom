import Foundation

/// Looks up a localized string for the app's current language. Keys are the English
/// source strings; Simplified Chinese lives in `zh-Hans.lproj/Localizable.strings`.
func L(_ key: String) -> String {
    NSLocalizedString(key, comment: "")
}

/// A localized string with `{0}`, `{1}`… placeholders replaced by the string arguments.
/// Chinese doesn't inflect for plural, so one form works for every count.
func L(_ key: String, _ arguments: String...) -> String {
    var result = NSLocalizedString(key, comment: "")
    for (index, argument) in arguments.enumerated() {
        result = result.replacingOccurrences(of: "{\(index)}", with: argument)
    }
    return result
}
