export function initialOf(gameTag: string) {
  return Array.from(gameTag)[0]?.toUpperCase()
}
