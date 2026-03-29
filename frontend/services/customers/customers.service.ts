import api from "../api.service";
import { CustomerFilters, PaginatedResponse, Customer } from "@/types";

export const getCustomers = async (
  filters: CustomerFilters = {}
) => {
  try {
    const params = { expand: "company", ...filters };
    const response = await api.get("/customers/", { params });
    return response.data;
  } catch (error) {
    console.error("Error fetching customers:", error);
    throw error;
  }
};

export const getCustomer = async (uuid: string) => {
  try {
    const response = await api.get(`/customers/${uuid}/`, {
      params: { expand: "company,representative" },
    });
    return response.data;
  } catch (error) {
    console.error("Error fetching customer:", error);
    throw error;
  }
};
