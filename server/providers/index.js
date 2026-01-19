import { ClaudeProvider } from './claude-provider.js';
import { OpencodeProvider } from './opencode-provider.js';
import { GoogleProvider } from './google-provider.js';
import { OllamaProvider } from './ollama-provider.js';
import { SyntheticProvider } from './synthetic-provider.js';
import { CoworkProvider } from './cowork-provider.js';
import { JSVizProvider } from './jsviz-provider.js';

// Provider registry
const providers = {
  claude: ClaudeProvider,
  opencode: OpencodeProvider,
  google: GoogleProvider,
  ollama: OllamaProvider,
  synthetic: SyntheticProvider,
  cowork: CoworkProvider,
  jsviz: JSVizProvider
};

// Provider instance cache
const providerInstances = new Map();

/**
 * Get a provider instance by name
 * Instances are cached and reused
 *
 * @param {string} providerName - 'claude' or 'opencode'
 * @param {Object} [config] - Provider configuration
 * @returns {BaseProvider} Provider instance
 */
export function getProvider(providerName, config = {}) {
  const name = providerName?.toLowerCase() || 'claude';

  if (!providers[name]) {
    throw new Error(`Unknown provider: ${name}. Available providers: ${Object.keys(providers).join(', ')}`);
  }

  // Check cache
  const cacheKey = `${name}:${JSON.stringify(config)}`;
  if (providerInstances.has(cacheKey)) {
    return providerInstances.get(cacheKey);
  }

  // Create new instance
  const ProviderClass = providers[name];
  const instance = new ProviderClass(config);
  providerInstances.set(cacheKey, instance);

  return instance;
}

/**
 * Get list of available provider names
 * @returns {string[]}
 */
export function getAvailableProviders() {
  return Object.keys(providers);
}

/**
 * Register a custom provider
 * @param {string} name - Provider name
 * @param {typeof BaseProvider} ProviderClass - Provider class
 */
export function registerProvider(name, ProviderClass) {
  providers[name.toLowerCase()] = ProviderClass;
}

/**
 * Clear provider instance cache
 */
export async function clearProviderCache() {
  for (const instance of providerInstances.values()) {
    if (instance.cleanup) {
      await instance.cleanup();
    }
  }
  providerInstances.clear();
}

// Export classes for direct use
export { ClaudeProvider } from './claude-provider.js';
export { OpencodeProvider } from './opencode-provider.js';
export { GoogleProvider } from './google-provider.js';
export { OllamaProvider } from './ollama-provider.js';
export { SyntheticProvider } from './synthetic-provider.js';
export { CoworkProvider } from './cowork-provider.js';
export { JSVizProvider } from './jsviz-provider.js';
export { BaseProvider } from './base-provider.js';