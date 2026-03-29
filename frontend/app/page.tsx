import { Suspense } from 'react'
import CustomerList from './components/customers/CustomerList'

export default function Page() {
  return (
    <Suspense>
      <CustomerList />
    </Suspense>
  )
}
