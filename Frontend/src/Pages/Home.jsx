import React, { useEffect, useRef, useState } from 'react'
import { Share, ArrowUp, MicIcon } from 'lucide-react'
import axios from 'axios'

import ReactMarkdown from 'react-markdown'
import remarkGfm from 'remark-gfm'

import { Prism as SyntaxHighlighter }
from 'react-syntax-highlighter'

import { oneDark }
from 'react-syntax-highlighter/dist/esm/styles/prism'

const Home = () => {

  const [input, setInput] = useState('')

  const [messages, setMessages] = useState([
    {
      role: 'AI',
      content: "I'm your AI assitant. How can i assist you?"
    },
  ])

  // Scroll Ref
  const messagesContainerRef = useRef(null)

  // Auto Scroll
  useEffect(() => {

    const container = messagesContainerRef.current

    if (container) {
      container.scrollTo({
        top: container.scrollHeight,
        behavior: 'smooth'
      })
    }

  }, [messages])

  // Send Input
  const handleInputSend = async (e) => {

    e.preventDefault()

    if (!input.trim()) return

    const userMessage = {
      role: 'HUMAN',
      content: input
    }

    // Show user message instantly
    setMessages(prev => [...prev, userMessage])

    const currentInput = input

    setInput('')

    try {

      const res = await axios.post(
        'http://127.0.0.1:8000/chat',
        {
          conversations: messages,
          current_user_input: currentInput
        }
      )

      setMessages(prev => [
        ...prev,
        {
          role: 'AI',
          content: res.data.response
        }
      ])

    } catch (err) {
      console.log(err)
    }
  }

  return (

    <div className='w-full h-screen flex bg-white'>

      {/* Sidebar */}
      <div className='w-[5%] border-r border-gray-200'></div>

      {/* Main */}
      <div className='w-[95%] flex flex-col h-screen'>

        {/* Navbar */}
        <div className='flex items-center justify-between p-5 border-b border-gray-100 shrink-0'>

          <p className='text-xl font-semibold'>
            CarlzGPT
          </p>

          <button className='flex items-center gap-2 border border-gray-300 px-4 py-2 rounded-full hover:bg-gray-100 transition'>
            <Share size={18} />
            Share
          </button>

        </div>

        {/* Chat Layout */}
        <div className='flex-1 flex flex-col min-h-0'>

          {/* Empty State */}
          {messages.length === 0 ? (

            <div className='flex-1 flex flex-col items-center justify-center px-4'>

              <div className='w-full max-w-3xl flex flex-col gap-6'>

                <h1 className='text-4xl font-semibold text-center text-gray-700'>
                  Good to see you.
                </h1>

              </div>

            </div>

          ) : (

            <>

              {/* Messages */}
              <div
                ref={messagesContainerRef}
                className='flex-1 overflow-y-auto'
              >

                <div className='max-w-4xl mx-auto w-full px-6 py-6 space-y-6'>

                  {messages.map((item, index) => (

                    <div
                      key={index}
                      className={`flex ${
                        item.role === 'AI'
                          ? 'justify-start'
                          : 'justify-end'
                      }`}
                    >

                      <div
                        className={`max-w-[75%] px-5 py-4 rounded-3xl break-words overflow-hidden ${
                          item.role === 'AI'
                            ? 'bg-gray-100 text-black'
                            : 'bg-black text-white'
                        }`}
                      >

                        <ReactMarkdown
                          remarkPlugins={[remarkGfm]}
                          components={{

                            code({
                              inline,
                              className,
                              children,
                              ...props
                            }) {

                              const match =
                                /language-(\w+)/.exec(className || '')

                              return !inline && match ? (

                                <SyntaxHighlighter
                                  style={oneDark}
                                  language={match[1]}
                                  PreTag="div"
                                  {...props}
                                >

                                  {String(children).replace(/\n$/, '')}

                                </SyntaxHighlighter>

                              ) : (

                                <code className='bg-gray-300 text-black px-1 py-0.5 rounded'>

                                  {children}

                                </code>
                              )
                            },

                            table({ children }) {
                              return (
                                <div className='overflow-x-auto my-4'>
                                  <table className='border border-gray-300 border-collapse w-full'>
                                    {children}
                                  </table>
                                </div>
                              )
                            },

                            th({ children }) {
                              return (
                                <th className='border border-gray-300 px-4 py-2 bg-gray-200'>
                                  {children}
                                </th>
                              )
                            },

                            td({ children }) {
                              return (
                                <td className='border border-gray-300 px-4 py-2'>
                                  {children}
                                </td>
                              )
                            }

                          }}
                        >

                          {item.content}

                        </ReactMarkdown>

                      </div>

                    </div>

                  ))}

                </div>

              </div>

              {/* Bottom Input */}
              <div className='p-4 border-t border-gray-200 bg-white shrink-0'>

                <div className='max-w-4xl mx-auto relative'>

                  <textarea
                    placeholder='Ask anything...'
                    rows={2}
                    value={input}
                    onChange={(e) => setInput(e.target.value)}
                    onKeyDown={(e) => {

                      if (
                        e.key === 'Enter' &&
                        !e.shiftKey
                      ) {

                        handleInputSend(e)
                      }
                    }}
                    className='w-full border border-gray-300 rounded-3xl px-6 py-4 pr-28 resize-none outline-none focus:border-gray-400'
                  />

                  {/* Mic */}
                  <button className='absolute right-16 bottom-5 text-gray-600 hover:text-black transition'>

                    <MicIcon size={22} />

                  </button>

                  {/* Send */}
                  <button
                    onClick={(e) => handleInputSend(e)}
                    className='absolute right-4 bottom-4 bg-black text-white rounded-full p-2 hover:opacity-80 transition'
                  >

                    <ArrowUp size={18} />

                  </button>

                </div>

              </div>

            </>

          )}

        </div>

      </div>

    </div>
  )
}

export default Home