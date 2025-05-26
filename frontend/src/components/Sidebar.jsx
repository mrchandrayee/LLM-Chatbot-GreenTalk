import { Fragment } from 'react'
import { Dialog, Transition } from '@headlessui/react'
import { useChatStore } from '../store/chatStore'

const Sidebar = ({ sidebarOpen, setSidebarOpen }) => {
  const { sessions, currentSession, setCurrentSession, createSession } = useChatStore()

  const handleNewChat = () => {
    createSession()
    setSidebarOpen(false)
  }

  const handleSessionSelect = (session) => {
    setCurrentSession(session)
    setSidebarOpen(false)
  }

  return (
    <>
      {/* Mobile sidebar */}
      <Transition.Root show={sidebarOpen} as={Fragment}>
        <Dialog as="div" className="relative z-50 lg:hidden" onClose={setSidebarOpen}>
          <Transition.Child
            as={Fragment}
            enter="transition-opacity ease-linear duration-300"
            enterFrom="opacity-0"
            enterTo="opacity-100"
            leave="transition-opacity ease-linear duration-300"
            leaveFrom="opacity-100"
            leaveTo="opacity-0"
          >
            <div className="fixed inset-0 bg-gray-900/80" />
          </Transition.Child>

          <div className="fixed inset-0 flex">
            <Transition.Child
              as={Fragment}
              enter="transition ease-in-out duration-300 transform"
              enterFrom="-translate-x-full"
              enterTo="translate-x-0"
              leave="transition ease-in-out duration-300 transform"
              leaveFrom="translate-x-0"
              leaveTo="-translate-x-full"
            >
              <Dialog.Panel className="relative mr-16 flex w-full max-w-xs flex-1">
                <div className="absolute left-full top-0 flex w-16 justify-center pt-5">
                  <button type="button" className="-m-2.5 p-2.5" onClick={() => setSidebarOpen(false)}>
                    <span className="sr-only">Close sidebar</span>
                    <svg className="h-6 w-6 text-white" fill="none" viewBox="0 0 24 24" strokeWidth="1.5" stroke="currentColor">
                      <path strokeLinecap="round" strokeLinejoin="round" d="M6 18L18 6M6 6l12 12" />
                    </svg>
                  </button>
                </div>
                <SidebarContent onNewChat={handleNewChat} onSessionSelect={handleSessionSelect} />
              </Dialog.Panel>
            </Transition.Child>
          </div>
        </Dialog>
      </Transition.Root>

      {/* Static sidebar for desktop */}
      <div className="hidden lg:fixed lg:inset-y-0 lg:z-50 lg:flex lg:w-64 lg:flex-col">
        <SidebarContent onNewChat={handleNewChat} onSessionSelect={handleSessionSelect} />
      </div>
    </>
  )
}

const SidebarContent = ({ onNewChat, onSessionSelect }) => {
  const { sessions, currentSession } = useChatStore()

  return (
    <div className="flex grow flex-col gap-y-5 overflow-y-auto bg-gray-900 px-6 pb-4">
      <div className="flex h-16 shrink-0 items-center">
        <div className="flex items-center gap-x-3">
          <div className="h-8 w-8 rounded-lg bg-green-600 flex items-center justify-center">
            <svg className="h-5 w-5 text-white" fill="none" viewBox="0 0 24 24" strokeWidth="1.5" stroke="currentColor">
              <path strokeLinecap="round" strokeLinejoin="round" d="M11.42 15.17L17.25 21A2.652 2.652 0 0021 17.25l-5.877-5.877M11.42 15.17l2.496-3.03c.317-.384.74-.626 1.208-.766M11.42 15.17l-4.655 5.653a2.548 2.548 0 11-3.586-3.586l6.837-5.63m5.108-.233c.55-.164 1.163-.188 1.743-.14a4.5 4.5 0 004.486-6.336l-3.276 3.277a3.004 3.004 0 01-2.25-2.25l3.276-3.276a4.5 4.5 0 00-6.336 4.486c.091 1.076-.071 2.264-.904 2.95l-.102.085m-1.745 1.437L5.909 7.5H4.5L2.25 3.75l1.5-1.5L7.5 4.5v1.409l4.26 4.26m-1.745 1.437l1.745-1.437m6.615 8.206L15.75 15.75M4.867 19.125h.008v.008h-.008v-.008z" />
            </svg>
          </div>
          <h2 className="text-white text-sm font-semibold">EcoBot</h2>
        </div>
      </div>

      <nav className="flex flex-1 flex-col">
        <div className="space-y-1">
          <button
            onClick={onNewChat}
            className="w-full flex items-center gap-x-3 rounded-md bg-gray-800 px-3 py-2 text-left text-sm font-semibold text-white hover:bg-gray-700"
          >
            <svg className="h-4 w-4" fill="none" viewBox="0 0 24 24" strokeWidth="1.5" stroke="currentColor">
              <path strokeLinecap="round" strokeLinejoin="round" d="M12 4.5v15m7.5-7.5h-15" />
            </svg>
            New Chat
          </button>
        </div>

        <div className="mt-6">
          <div className="text-xs font-semibold leading-6 text-gray-400">Chat History</div>
          <ul role="list" className="mt-2 space-y-1">
            {sessions.length === 0 ? (
              <li className="text-gray-400 text-sm px-3 py-2">No conversations yet</li>
            ) : (
              sessions.map((session) => (
                <li key={session.id}>
                  <button
                    onClick={() => onSessionSelect(session)}
                    className={`${
                      currentSession?.id === session.id
                        ? 'bg-gray-800 text-white'
                        : 'text-gray-300 hover:text-white hover:bg-gray-800'
                    } group flex w-full items-center gap-x-3 rounded-md p-2 text-sm leading-6 font-medium`}
                  >
                    <svg className="h-4 w-4 shrink-0" fill="none" viewBox="0 0 24 24" strokeWidth="1.5" stroke="currentColor">
                      <path strokeLinecap="round" strokeLinejoin="round" d="M8.625 12a.375.375 0 11-.75 0 .375.375 0 01.75 0zm0 0H8.25m4.125 0a.375.375 0 11-.75 0 .375.375 0 01.75 0zm0 0H12m4.125 0a.375.375 0 11-.75 0 .375.375 0 01.75 0zm0 0h-.375M21 12c0 4.556-4.03 8.25-9 8.25a9.764 9.764 0 01-2.555-.337A5.972 5.972 0 015.41 20.97a5.969 5.969 0 01-.474-.065 4.48 4.48 0 00.978-2.025c.09-.457-.133-.901-.467-1.226C3.93 16.178 3 14.189 3 12c0-4.556 4.03-8.25 9-8.25s9 3.694 9 8.25z" />
                    </svg>
                    <span className="truncate">{session.title}</span>
                  </button>
                </li>
              ))
            )}
          </ul>
        </div>

        <div className="mt-auto">
          <div className="rounded-md bg-gray-800 p-4">
            <div className="text-xs text-gray-300">
              <div className="font-semibold mb-1">Environmental Guidelines</div>
              <div>Get instant help with India's environmental regulations and compliance requirements.</div>
            </div>
          </div>
        </div>
      </nav>
    </div>
  )
}

export default Sidebar
