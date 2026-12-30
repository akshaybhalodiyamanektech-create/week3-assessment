const LABELS = {
  placed: "Order placed",
  shipped: "On the way",
  delivered: "Delivered",
  cancelled: "Cancelled",
};

const rupees = new Intl.NumberFormat("en-IN", { style: "currency", currency: "INR" });

export function formatRupees(paise) {
  if (!Number.isInteger(paise)) throw new TypeError("paise must be an integer");
  return rupees.format(paise / 100);
}

export function statusLabel(status) {
  if (!Object.hasOwn(LABELS, status)) throw new RangeError(`Unknown status: ${status}`);
  return LABELS[status];
}
