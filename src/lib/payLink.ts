import data from '../data/challenges2027.json';
// Link for a round's Register & pay button: the challenge's own payment form (with the round
// pre-selected) when one is set, otherwise the round's Wix booking page.
export function payLink(c: any[]): string {
  const d: any = data;
  const form = d.payUrl?.[c[0]];
  if (form) {
    const r = d.payRound?.[c[5]];
    return r ? `${form}?${d.payField}=${encodeURIComponent(r)}` : form;
  }
  return d.bookingBase + c[5];
}
