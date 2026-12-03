import { createSlice } from "@reduxjs/toolkit";

const initialState = {
  items: [],
  totalQuantity: 0,
  totalAmount: 0,
};

function recalculateTotals(state) {
  state.totalQuantity = state.items.reduce(
    (total, item) => total + item.quantity,
    0,
  );
  state.totalAmount = Number(
    state.items
      .reduce((total, item) => total + item.price * item.quantity, 0)
      .toFixed(2),
  );
}

const cartSlice = createSlice({
  name: "cart",
  initialState,
  reducers: {
    addToCart(state, action) {
      const product = action.payload;
      const existingItem = state.items.find((item) => item.id === product.id);

      if (existingItem) {
        existingItem.quantity += 1;
      } else {
        state.items.push({ ...product, quantity: 1 });
      }

      recalculateTotals(state);
    },
    removeFromCart(state, action) {
      state.items = state.items.filter((item) => item.id !== action.payload);
      recalculateTotals(state);
    },
    updateQuantity(state, action) {
      const { id, quantity } = action.payload;
      const item = state.items.find((product) => product.id === id);

      if (!item || !Number.isInteger(quantity)) return;
      if (quantity <= 0) {
        state.items = state.items.filter((product) => product.id !== id);
      } else {
        item.quantity = quantity;
      }

      recalculateTotals(state);
    },
    incrementQuantity(state, action) {
      const item = state.items.find((product) => product.id === action.payload);
      if (!item) return;
      item.quantity += 1;
      recalculateTotals(state);
    },
    decrementQuantity(state, action) {
      const item = state.items.find((product) => product.id === action.payload);
      if (!item) return;

      if (item.quantity <= 1) {
        state.items = state.items.filter((product) => product.id !== action.payload);
      } else {
        item.quantity -= 1;
      }

      recalculateTotals(state);
    },
    clearCart(state) {
      state.items = [];
      recalculateTotals(state);
    },
  },
});

export const {
  addToCart,
  removeFromCart,
  updateQuantity,
  incrementQuantity,
  decrementQuantity,
  clearCart,
} = cartSlice.actions;

export const selectCartItems = (state) => state.cart.items;
export const selectCartQuantity = (state) => state.cart.totalQuantity;
export const selectCartTotal = (state) => state.cart.totalAmount;

export default cartSlice.reducer;
