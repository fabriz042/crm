'use client'

import { useState, useEffect, useCallback } from 'react'
import { useRouter, usePathname, useSearchParams } from 'next/navigation'
import { getCustomers } from '@/services/customers/customers.service'
import { Customer, Company, CustomerOrdering, PaginatedResponse } from '@/types'
import CustomerFilters from './filters'

const PAGE_SIZE = 20

type SortableColumn = 'first_name' | 'company__name' | 'birth_date' | 'last_interaction_date'

function resolveCompany(company: string | Company | null | undefined): string {
  if (!company) return '—'
  if (typeof company === 'object') return company.name
  return company
}

export default function CustomerList() {
  const router = useRouter()
  const pathname = usePathname()
  const searchParams = useSearchParams()

  const search = searchParams.get('search') ?? ''
  const birthdayThisWeek = searchParams.get('birthday_this_week') === 'true'
  const ordering = searchParams.get('ordering') ?? ''
  const page = Math.max(1, parseInt(searchParams.get('page') ?? '1', 10))

  const [data, setData] = useState<PaginatedResponse<Customer> | null>(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(false)

  const push = useCallback(
    (updates: Record<string, string | null>) => {
      const params = new URLSearchParams(searchParams.toString())
      for (const [k, v] of Object.entries(updates)) {
        if (!v) params.delete(k)
        else params.set(k, v)
      }
      router.push(pathname + '?' + params.toString())
    },
    [searchParams, router, pathname]
  )

  useEffect(() => {
    setLoading(true)
    setError(false)
    getCustomers({
      search: search || undefined,
      birthday_this_week: birthdayThisWeek || undefined,
      ordering: ordering ? (ordering as CustomerOrdering) : undefined,
      page: page > 1 ? page : undefined,
    })
      .then(setData)
      .catch(() => setError(true))
      .finally(() => setLoading(false))
  }, [search, birthdayThisWeek, ordering, page])

  function handleSort(col: SortableColumn) {
    if (ordering === col) push({ ordering: `-${col}`, page: null })
    else if (ordering === `-${col}`) push({ ordering: null, page: null })
    else push({ ordering: col, page: null })
  }

  function sortIcon(col: SortableColumn) {
    if (ordering === col) return ' ↑'
    if (ordering === `-${col}`) return ' ↓'
    return ''
  }

  const totalPages = data ? Math.ceil(data.count / PAGE_SIZE) : 0
  const hasFilters = !!(search || birthdayThisWeek || ordering)
  const rows = data?.results ?? []

  return (
    <div className="min-h-screen bg-gray-50">
      <div className="max-w-7xl mx-auto px-6 py-8">

        {/* Header */}
        <div className="mb-6">
          <h1 className="text-2xl font-semibold text-gray-900">Customers</h1>
          {data && (
            <p className="text-sm text-gray-500 mt-1">
              {data.count.toLocaleString()} total
            </p>
          )}
        </div>

        <CustomerFilters
          search={search}
          birthdayThisWeek={birthdayThisWeek}
          hasFilters={hasFilters}
          onSearchChange={(v) => push({ search: v || null, page: null })}
          onBirthdayThisWeekChange={(v) => push({ birthday_this_week: v ? 'true' : null, page: null })}
          onClear={() => push({ search: null, birthday_this_week: null, ordering: null, page: null })}
        />

        {/* Table */}
        <div className="bg-white rounded-xl shadow-sm border border-gray-200 overflow-hidden">
          <table className="w-full text-sm">
            <thead>
              <tr className="border-b border-gray-200 bg-gray-50">
                {(
                  [
                    { label: 'Name', col: 'first_name' },
                    { label: 'Company', col: 'company__name' },
                    { label: 'Birthday', col: 'birth_date' },
                    { label: 'Last Interaction', col: 'last_interaction_date' },
                  ] as { label: string; col: SortableColumn }[]
                ).map(({ label, col }) => (
                  <th
                    key={col}
                    onClick={() => handleSort(col)}
                    className="text-left px-4 py-3 font-medium text-gray-600 cursor-pointer select-none hover:bg-gray-100 transition-colors"
                  >
                    {label}
                    <span className="text-blue-500 font-bold">{sortIcon(col)}</span>
                  </th>
                ))}
              </tr>
            </thead>
            <tbody className="divide-y divide-gray-100">
              {loading ? (
                <tr>
                  <td colSpan={4} className="px-4 py-12 text-center text-gray-400">
                    <div className="flex items-center justify-center gap-2">
                      <svg className="animate-spin h-4 w-4 text-gray-400" viewBox="0 0 24 24" fill="none">
                        <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4" />
                        <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8v8H4z" />
                      </svg>
                      Loading…
                    </div>
                  </td>
                </tr>
              ) : error ? (
                <tr>
                  <td colSpan={4} className="px-4 py-12 text-center text-red-400">
                    Failed to load customers.
                  </td>
                </tr>
              ) : rows.length === 0 ? (
                <tr>
                  <td colSpan={4} className="px-4 py-12 text-center text-gray-400">
                    No customers found.
                  </td>
                </tr>
              ) : (
                rows.map((c) => (
                  <tr key={c.uuid} className="hover:bg-gray-50 transition-colors">
                    <td className="px-4 py-3 font-medium text-gray-900">
                      {c.full_name}
                    </td>
                    <td className="px-4 py-3 text-gray-600">
                      {resolveCompany(c.company)}
                    </td>
                    <td className="px-4 py-3 text-gray-600">
                      {c.birthday ?? '—'}
                    </td>
                    <td className="px-4 py-3 text-gray-600">
                      {c.last_interaction ?? '—'}
                    </td>
                  </tr>
                )))
              }
            </tbody>
          </table>
        </div>

        {/* Pagination */}
        {totalPages > 1 && (
          <div className="mt-4 flex items-center justify-between text-sm">
            <p className="text-gray-500">
              Page {page} of {totalPages}
            </p>
            <div className="flex gap-2">
              <button
                disabled={page <= 1}
                onClick={() => push({ page: String(page - 1) })}
                className="px-3 py-1.5 border border-gray-300 rounded-md bg-white hover:bg-gray-50 disabled:opacity-40 disabled:cursor-not-allowed transition-colors"
              >
                ← Previous
              </button>
              <button
                disabled={page >= totalPages}
                onClick={() => push({ page: String(page + 1) })}
                className="px-3 py-1.5 border border-gray-300 rounded-md bg-white hover:bg-gray-50 disabled:opacity-40 disabled:cursor-not-allowed transition-colors"
              >
                Next →
              </button>
            </div>
          </div>
        )}

      </div>
    </div>
  )
}
