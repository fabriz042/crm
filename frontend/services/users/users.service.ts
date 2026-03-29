import api from "../api.service";
import { User, PaginatedResponse } from "@/types";

export const getUsers = async (): Promise<PaginatedResponse<User>> => {
  try {
    const response = await api.get("/users/");
    return response.data;
  } catch (error) {
    console.error("Error fetching users:", error);
    throw error;
  }
};
