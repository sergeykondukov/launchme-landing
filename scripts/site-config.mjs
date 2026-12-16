/**
 * Stable LaunchMe website download used across:
 * - Header partials (via build-headers.mjs)
 * - Hero + article download badges (via build-download-badges.mjs)
 *
 * The current versioned file is selected only in updates/appcast.xml.
 * build_download.py copies that signed payload to this stable URL during build.
 * Release changes never require changing website links or translation hashes.
 */
export const DMG_FILENAME = 'LaunchMe.dmg';
export const DMG_PATH = `/updates/${DMG_FILENAME}`;
export const SITE_ORIGIN = 'https://launchmeapp.com';
export const DMG_ABS_URL = `${SITE_ORIGIN}${DMG_PATH}`;

/** Legacy Mac App Store listing — replaced in CTAs with DMG_PATH / DMG_ABS_URL. */
export const LAUNCHME_MAC_APP_STORE_URL =
  'https://apps.apple.com/app/apple-store/id6751939046?pt=128114906&ct=Website&mt=8';
