import { Company } from '@/types/company'
import { User } from '@/types/user'

export interface Customer {
  uuid: string
  full_name: string
  birthday: string | null
  last_interaction: string | null
  company: string | Company
  representative: string | User
}

export type CustomerOrdering =
  | 'first_name' | '-first_name'
  | 'last_name' | '-last_name'
  | 'company__name' | '-company__name'
  | 'birth_date' | '-birth_date'
  | 'last_interaction_date' | '-last_interaction_date'

export interface CustomerFilters {
  search?: string
  birthday_this_week?: boolean
  ordering?: CustomerOrdering
  page?: number
}